import argparse
import json
import math
import os
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg


def zoom_pan(im, w, h, scale=1.0, cx=0.5, cy=0.5, dx=0, dy=0):
    cw, ch = int(w / scale), int(h / scale)
    x0 = max(0, min(w - cw, int(cx * w - cw / 2) + dx))
    y0 = max(0, min(h - ch, int(cy * h - ch / 2) + dy))
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((w, h), Image.Resampling.LANCZOS)


def overlay_flat_cel_strokes(base_im, draft_im, ink_color=(24, 28, 36), outline_vfx=True):
    base = np.asarray(base_im, dtype=np.float32).copy()
    arr = np.asarray(draft_im, dtype=np.float32)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    red_m = (r - np.maximum(g, b)) > 55
    yellow_m = (np.minimum(r, g) - b) > 55
    purple_m = (np.minimum(r, b) - g) > 40
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    colored = red_m | yellow_m | purple_m
    black_m = (lum < 195) & (~colored)

    if outline_vfx and np.any(colored):
        cm_im = Image.fromarray((colored.astype(np.uint8) * 255))
        dilated = np.asarray(cm_im.filter(ImageFilter.MaxFilter(5)), dtype=np.uint8) > 128
        base[dilated & (~colored)] = np.array([20, 22, 28], dtype=np.float32)

    if np.any(black_m):
        alpha_k = np.clip((215.0 - lum) / 110.0, 0, 1) * (~colored).astype(np.float32)
        base = base * (1.0 - alpha_k[:, :, None]) + np.array(ink_color, dtype=np.float32) * alpha_k[:, :, None]

    if np.any(red_m):
        base[red_m] = np.array([230, 46, 45], dtype=np.float32)
    if np.any(yellow_m):
        base[yellow_m] = np.array([255, 199, 44], dtype=np.float32)
    if np.any(purple_m):
        base[purple_m] = np.array([155, 48, 255], dtype=np.float32)

    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


def synth_sfx(n_src, fps_src, events, wav_path, mute_ranges=None):
    sr = 44100
    total_dur = n_src / fps_src
    n_samples = int(total_dur * sr)
    audio = np.zeros((n_samples, 2), dtype=np.float32)
    rng = np.random.default_rng(42)

    t_all = np.linspace(0, total_dur, n_samples, endpoint=False)
    drone = np.sin(2 * np.pi * 48 * t_all) * 0.09 + np.sin(2 * np.pi * 72 * t_all) * 0.04
    for m0, m1 in (mute_ranges or []):
        drone[int(m0 * sr):int(m1 * sr)] = 0.0
    audio[:, 0] += drone
    audio[:, 1] += drone

    for ev in events:
        t_sec = ev["frame"] / fps_src
        dur = ev.get("dur", 0.35)
        kind = ev.get("kind", "whoosh")
        vol = ev.get("vol", 0.65)
        freq = ev.get("freq", 150.0)
        i0 = max(0, int(t_sec * sr))
        i1 = min(n_samples, i0 + int(dur * sr))
        n = i1 - i0
        if n <= 0:
            continue
        t = np.linspace(0, n / sr, n, endpoint=False)
        if kind == "whoosh":
            noise = rng.normal(0, 1, n)
            env = (np.sin(np.pi * t / (n / sr)) ** 1.5) * np.exp(-2.2 * t / (n / sr))
            sig = np.convolve(noise, np.ones(18) / 18.0, mode="same") * env
            sig += 0.35 * np.sin(2 * np.pi * (freq * (1.8 - 1.2 * t / (n / sr))) * t) * env
        elif kind == "slash":
            env = np.exp(-9.0 * t / (n / sr))
            noise = rng.normal(0, 1, n) * np.exp(-14.0 * t / (n / sr))
            ring = np.sin(2 * np.pi * 1650 * t) * 0.25 + np.sin(2 * np.pi * 2480 * t) * 0.18
            sig = (noise * 0.65 + ring) * env
        elif kind == "boom":
            env = np.exp(-4.5 * t / (n / sr))
            f_sweep = freq * np.exp(-2.8 * t / (n / sr)) + 28.0
            punch = np.tanh(np.sin(2 * np.pi * np.cumsum(f_sweep) / sr) * 2.4) * env
            rumble = np.convolve(rng.normal(0, 1, n), np.ones(45) / 45.0, mode="same") * env * 0.7
            sig = punch * 0.85 + rumble * 0.45
        elif kind == "zap":
            env = np.exp(-6.0 * t / (n / sr))
            buzz = np.sign(np.sin(2 * np.pi * (freq + 350 * np.sin(45 * t)) * t)) * 0.25
            crackle = rng.normal(0, 1, n) * (rng.random(n) > 0.72) * 0.75
            sig = (buzz + crackle) * env
        else:
            sig = np.zeros(n)
        audio[i0:i1, 0] += sig * vol
        audio[i0:i1, 1] += sig * vol

    audio = np.tanh(audio * 0.92)
    pcm = (np.clip(audio, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def main():
    parser = argparse.ArgumentParser(description="Composite sliced flat-cel keyframes + draft VFX into rhythm-locked MP4s.")
    parser.add_argument("--video", required=True, help="Original rough draft MP4")
    parser.add_argument("--sliced-dir", required=True, help="Directory containing fNNN.png painted keyframes")
    parser.add_argument("--out-dir", required=True, help="Output directory")
    parser.add_argument("--clean-bg", help="Optional spotless Clean BG PNG plate for interstitial frames")
    parser.add_argument("--sfx-events-json", help="Optional JSON file with {events: [...], mute_ranges: [...]}")
    parser.add_argument("--prefix", default="sakuga_comp", help="Output filename prefix")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    w, h = 1280, 720
    props = imageio_ffmpeg.read_frames(args.video)
    header = next(props)
    fps_src = float(header["fps"])
    fps_out = int(round(fps_src * 2))  # On-Twos Cel over On-Ones Camera!
    sw, sh = header["size"]
    drafts = [
        Image.fromarray(np.frombuffer(raw, dtype=np.uint8).reshape((sh, sw, 3))).resize((w, h), Image.Resampling.LANCZOS)
        for raw in props
    ]
    n_src = len(drafts)

    painted = {}
    for fn in sorted(os.listdir(args.sliced_dir)):
        if fn.startswith("f") and fn.endswith(".png"):
            painted[int(fn[1:4])] = Image.open(os.path.join(args.sliced_dir, fn)).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)

    if args.clean_bg and os.path.exists(args.clean_bg):
        clean_bg = Image.open(args.clean_bg).convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
    elif painted:
        first_arr = np.asarray(painted[min(painted)], dtype=np.float32)
        sky_rgb = tuple(int(x) for x in np.median(first_arr[10:60, 10:200, :], axis=(0, 1)))
        clean_bg = Image.new("RGB", (w, h), sky_rgb)
    else:
        clean_bg = Image.new("RGB", (w, h), (220, 228, 236))

    # Auto-detect Black Impact Frames & SFX peaks if no custom JSON provided
    sfx_events = []
    mute_ranges = []
    if args.sfx_events_json and os.path.exists(args.sfx_events_json):
        with open(args.sfx_events_json, "r", encoding="utf-8") as fp:
            cfg = json.load(fp)
            sfx_events = cfg.get("events", [])
            mute_ranges = cfg.get("mute_ranges", [])
    else:
        for i, im in enumerate(drafts):
            arr = np.asarray(im, dtype=np.float32)
            ink = float(np.mean(np.any(arr < 225, axis=2)))
            if ink > 0.85:
                sfx_events.append({"frame": i, "kind": "boom", "vol": 1.0, "dur": 0.65, "freq": 115})
                sfx_events.append({"frame": i, "kind": "slash", "vol": 0.85, "dur": 0.35})
                mute_ranges.append((max(0.0, (i - 4) / fps_src), max(0.0, (i - 0.1) / fps_src)))
            elif i in painted and i > 0:
                sfx_events.append({"frame": i, "kind": "whoosh", "vol": 0.55, "dur": 0.32, "freq": 165})

    wav_path = os.path.join(args.out_dir, f"{args.prefix}_sfx.wav")
    synth_sfx(n_src, fps_src, sfx_events, wav_path, mute_ranges)

    full_tmp = os.path.join(args.out_dir, "_tmp_full.mp4")
    sbs_tmp = os.path.join(args.out_dir, "_tmp_sbs.mp4")
    fw, fh, bar = 640, 360, 36
    w_full = imageio_ffmpeg.write_frames(full_tmp, size=(w, h), fps=fps_out, codec="libx264", pix_fmt_out="yuv420p", macro_block_size=1)
    w_sbs = imageio_ffmpeg.write_frames(sbs_tmp, size=(fw * 2, fh + bar), fps=fps_out, codec="libx264", pix_fmt_out="yuv420p", macro_block_size=1)
    w_full.send(None)
    w_sbs.send(None)

    for src_f in range(n_src):
        d_im = drafts[src_f]
        d_arr = np.asarray(d_im, dtype=np.float32)
        is_black_impact = float(np.mean(np.any(d_arr < 225, axis=2))) > 0.85
        d_small = d_im.resize((fw, fh), Image.Resampling.LANCZOS)

        for sub_i in (0, 1):
            if is_black_impact:
                if sub_i == 0:
                    im = d_im
                else:
                    im = Image.fromarray((255 - np.asarray(d_im, dtype=np.uint8)))
            elif src_f in painted:
                amp = 8 if sub_i == 0 else 2
                ang = (src_f + sub_i * 0.5) * 13.1
                im = zoom_pan(painted[src_f], w, h, scale=1.02, dx=int(math.sin(ang) * amp), dy=int(math.cos(ang * 1.4) * amp))
            else:
                im = overlay_flat_cel_strokes(clean_bg, d_im)

            w_full.send(np.asarray(im, dtype=np.uint8).tobytes())
            sbs = Image.new("RGB", (fw * 2, fh + bar), (20, 24, 32))
            dr = ImageDraw.Draw(sbs)
            sbs.paste(d_small, (0, bar))
            sbs.paste(im.resize((fw, fh), Image.Resampling.LANCZOS), (fw, bar))
            t_cur = (src_f + sub_i * 0.5) / fps_src
            dr.text((14, 10), f"ORIGINAL DRAFT | f{src_f:03d}/{n_src-1} ({t_cur:.2f}s)", fill=(220, 226, 235))
            dr.text((fw + 14, 10), f"COMPOSITE | 1:1 Rhythm Locked", fill=(255, 199, 44))
            w_sbs.send(np.asarray(sbs, dtype=np.uint8).tobytes())

    w_full.close()
    w_sbs.close()

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    full_mp4 = os.path.join(args.out_dir, f"{args.prefix}_full.mp4")
    sbs_mp4 = os.path.join(args.out_dir, f"{args.prefix}_side_by_side.mp4")
    for src_v, dst_v in [(full_tmp, full_mp4), (sbs_tmp, sbs_mp4)]:
        subprocess.run([ffmpeg_exe, "-y", "-i", src_v, "-i", wav_path, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", dst_v], check=True)
        os.remove(src_v)
        print("Saved:", dst_v)


if __name__ == "__main__":
    main()
