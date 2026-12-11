import argparse
import json
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg


def frame_stats(arr):
    non_white = np.any(arr < 230, axis=2)
    ink_ratio = float(np.mean(non_white))
    r, g, b = arr[:, :, 0].astype(float), arr[:, :, 1].astype(float), arr[:, :, 2].astype(float)
    red_mask = (r > 180) & (g < 80) & (b < 80)
    yellow_mask = (r > 180) & (g > 130) & (b < 80)
    purple_mask = (r > 100) & (b > 150) & (g < 80)
    return {
        "ink": round(ink_ratio, 4),
        "red": round(float(np.mean(red_mask)), 4),
        "yellow": round(float(np.mean(yellow_mask)), 4),
        "purple": round(float(np.mean(purple_mask)), 4),
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze a rough animation MP4 frame-by-frame and export contact sheets.")
    parser.add_argument("--video", required=True, help="Path to rough draft MP4")
    parser.add_argument("--out", required=True, help="Output directory for analysis artifacts")
    parser.add_argument("--diff-thresh", type=float, default=0.8, help="Deduplication diff threshold")
    parser.add_argument("--cut-thresh", type=float, default=18.0, help="Big-change highlight threshold")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    props = imageio_ffmpeg.read_frames(args.video)
    header = next(props)
    fps = float(header["fps"])
    w, h = header["size"]

    frames = [np.frombuffer(raw, dtype=np.uint8).reshape((h, w, 3)) for raw in props]
    n_frames = len(frames)
    duration = n_frames / fps

    proc = subprocess.run([ffmpeg_exe, "-i", args.video], capture_output=True, text=True)
    has_audio = "Audio:" in proc.stderr

    smalls = [
        np.asarray(Image.fromarray(f).resize((160, 90), Image.Resampling.BILINEAR), dtype=np.float32)
        for f in frames
    ]
    diffs = [0.0] + [float(np.mean(np.abs(smalls[i] - smalls[i - 1]))) for i in range(1, n_frames)]

    unique_groups = []
    start_idx = 0
    for i in range(1, n_frames):
        if diffs[i] > args.diff_thresh:
            unique_groups.append((start_idx, i - 1))
            start_idx = i
    unique_groups.append((start_idx, n_frames - 1))

    records = []
    impact_frames = []
    for idx, (s, e) in enumerate(unique_groups):
        trans_diff = 0.0 if idx == 0 else float(np.mean(np.abs(smalls[s] - smalls[unique_groups[idx - 1][0]])))
        st = frame_stats(frames[s])
        is_impact = st["ink"] > 0.85 and trans_diff > 120.0
        if is_impact:
            impact_frames.append(s)
        records.append({
            "uid": idx,
            "start_frame": s,
            "end_frame": e,
            "hold_frames": e - s + 1,
            "start_time": round(s / fps, 3),
            "end_time": round((e + 1) / fps, 3),
            "diff_from_prev": round(trans_diff, 2),
            "is_black_impact": is_impact,
            "stats": st,
        })

    out_json = os.path.join(args.out, "timeline_raw.json")
    with open(out_json, "w", encoding="utf-8") as fp:
        json.dump({
            "video": args.video,
            "width": w,
            "height": h,
            "fps": fps,
            "n_frames": n_frames,
            "duration": round(duration, 3),
            "has_audio": has_audio,
            "unique_count": len(records),
            "detected_black_impact_frames": impact_frames,
            "unique_drawings": records,
        }, fp, indent=2)

    print(f"Analyzed {n_frames} frames @ {fps:.2f} fps ({duration:.2f}s), {len(records)} unique drawings, impact frames: {impact_frames}")

    cols, rows = 4, 5
    per_sheet = cols * rows
    thumb_w = 384
    thumb_h = int(thumb_w * h / w)
    label_h = 28

    for sheet_idx in range(0, len(records), per_sheet):
        chunk = records[sheet_idx:sheet_idx + per_sheet]
        actual_rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * thumb_w, actual_rows * (thumb_h + label_h)), (235, 235, 240))
        draw = ImageDraw.Draw(sheet)
        for pos, r in enumerate(chunk):
            c, rw = pos % cols, pos // cols
            x0, y0 = c * thumb_w, rw * (thumb_h + label_h)
            im = Image.fromarray(frames[r["start_frame"]]).resize((thumb_w - 4, thumb_h - 4), Image.Resampling.LANCZOS)
            sheet.paste(im, (x0 + 2, y0 + label_h + 2))
            bcol = (220, 40, 40) if r["diff_from_prev"] > args.cut_thresh else (120, 120, 130)
            draw.rectangle([x0 + 1, y0 + label_h + 1, x0 + thumb_w - 2, y0 + label_h + thumb_h - 2], outline=bcol, width=2)
            txt = f"U{r['uid']:03d} | {r['start_time']:.2f}s (f{r['start_frame']}-{r['end_frame']}) d={r['diff_from_prev']:.0f}"
            draw.text((x0 + 6, y0 + 6), txt, fill=(20, 20, 30))
        sp = os.path.join(args.out, f"sheet_{sheet_idx // per_sheet + 1:02d}.png")
        sheet.save(sp)
        print("Saved:", sp)


if __name__ == "__main__":
    main()
