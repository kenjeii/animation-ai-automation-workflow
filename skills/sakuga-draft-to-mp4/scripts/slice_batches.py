import argparse
import json
import os
import shutil
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description="Slice a generated 2x2 grid into 4 clean 16:9 PNG keyframes.")
    parser.add_argument("--layout", required=True, help="Path to batch_layout.json")
    parser.add_argument("--batch", required=True, help="Batch name in batch_layout.json")
    parser.add_argument("--image", required=True, help="Path to generated 2x2 image")
    parser.add_argument("--out", required=True, help="Directory to save sliced fNNN.png frames")
    parser.add_argument("--skip-first", action="store_true", help="Skip top-left anchor panel in overlapping sliding-window mode")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    with open(args.layout, "r", encoding="utf-8") as fp:
        layout = json.load(fp)
    if args.batch not in layout["batches"]:
        raise ValueError(f"Unknown batch '{args.batch}'. Available: {list(layout['batches'].keys())}")

    fids = layout["batches"][args.batch]["frames"]
    gen_dir = os.path.join(os.path.dirname(args.layout), "generated_grids")
    os.makedirs(gen_dir, exist_ok=True)
    dst_grid = os.path.join(gen_dir, f"{args.batch}{os.path.splitext(args.image)[1] or '.jpg'}")
    shutil.copy2(args.image, dst_grid)

    im = Image.open(dst_grid).convert("RGB")
    w, h = im.size
    hw, hh = w // 2, h // 2
    pad = max(4, int(min(w, h) * 0.006))
    boxes = [
        (0, 0, hw - pad, hh - pad),
        (hw + pad, 0, w, hh - pad),
        (0, hh + pad, hw - pad, h),
        (hw + pad, hh + pad, w, h),
    ]

    for idx, (fid, box) in enumerate(zip(fids, boxes)):
        if idx == 0 and args.skip_first:
            print(f"Skipped locked overlap anchor f{fid:03d}")
            continue
        panel = im.crop(box).resize((args.width, args.height), Image.Resampling.LANCZOS)
        out_p = os.path.join(args.out, f"f{fid:03d}.png")
        panel.save(out_p)
        print(f"Sliced {args.batch}[{idx}] -> {out_p}")


if __name__ == "__main__":
    main()
