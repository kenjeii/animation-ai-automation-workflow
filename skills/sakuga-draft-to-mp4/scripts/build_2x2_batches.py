import argparse
import json
import os
import numpy as np
from PIL import Image, ImageDraw
import imageio_ffmpeg


def main():
    parser = argparse.ArgumentParser(description="Build 16:9 2x2 same-canvas keyframe grids from a draft MP4.")
    parser.add_argument("--video", required=True, help="Path to rough draft MP4")
    parser.add_argument("--out", required=True, help="Output batch directory")
    parser.add_argument("--batches-json", help="JSON mapping batch_name -> [f0, f1, f2, f3]")
    parser.add_argument("--auto-count", type=int, default=24, help="Auto-pick N evenly spaced frames if --batches-json omitted")
    parser.add_argument("--overlap", action="store_true", help="Auto-mode: overlap 1 anchor frame between consecutive 2x2 batches")
    parser.add_argument("--panel-w", type=int, default=960)
    parser.add_argument("--panel-h", type=int, default=540)
    args = parser.parse_args()

    raw_dir = os.path.join(args.out, "input_grids")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(os.path.join(args.out, "generated_grids"), exist_ok=True)
    os.makedirs(os.path.join(args.out, "sliced_frames"), exist_ok=True)

    props = imageio_ffmpeg.read_frames(args.video)
    header = next(props)
    sw, sh = header["size"]
    frames = [Image.fromarray(np.frombuffer(raw, dtype=np.uint8).reshape((sh, sw, 3))) for raw in props]
    n = len(frames)

    if args.batches_json:
        with open(args.batches_json, "r", encoding="utf-8") as fp:
            batches = json.load(fp)
    else:
        picks = sorted(set(int(round(i)) for i in np.linspace(0, n - 1, min(args.auto_count, n))))
        batches = {}
        step = 3 if args.overlap else 4
        b_idx = 1
        i = 0
        while i < len(picks):
            chunk = picks[i:i + 4]
            while len(chunk) < 4:
                chunk.append(picks[-1])
            batches[f"batch{b_idx:02d}"] = chunk
            if i + 4 >= len(picks):
                break
            i += step
            b_idx += 1

    pw, ph = args.panel_w, args.panel_h
    layout = {"grid_cols": 2, "grid_rows": 2, "canvas": [pw * 2, ph * 2], "batches": {}}

    for name, fids in batches.items():
        if len(fids) != 4:
            raise ValueError(f"Batch {name} must contain exactly 4 frame indices, got {len(fids)}")
        canvas = Image.new("RGB", (pw * 2, ph * 2), (255, 255, 255))
        draw = ImageDraw.Draw(canvas)
        for pos, fid in enumerate(fids):
            c, r = pos % 2, pos // 2
            im = frames[fid].resize((pw, ph), Image.Resampling.LANCZOS)
            canvas.paste(im, (c * pw, r * ph))
        draw.line([(pw, 0), (pw, ph * 2)], fill=(0, 0, 0), width=4)
        draw.line([(0, ph), (pw * 2, ph)], fill=(0, 0, 0), width=4)
        out_p = os.path.join(raw_dir, f"{name}.png")
        canvas.save(out_p)
        layout["batches"][name] = {"frames": fids, "input_grid": out_p}
        print(f"Saved {out_p}: {fids}")

    layout_path = os.path.join(args.out, "batch_layout.json")
    with open(layout_path, "w", encoding="utf-8") as fp:
        json.dump(layout, fp, indent=2)
    print("Saved layout:", layout_path)


if __name__ == "__main__":
    main()
