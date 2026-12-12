import argparse
from collections import deque
import os
import numpy as np
from PIL import Image, ImageFilter


def extract_cel_bfs(im_rgb, bg_rgb=None, dist_thresh=14.0, warm_olive_key=False):
    """Extract a watertight RGBA character/prop cel from a uniform flat background using
    border-seeded BFS flood-fill (stopping cleanly at closed black ink outlines)."""
    arr = np.asarray(im_rgb.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    if bg_rgb is None:
        bg_rgb = np.median(arr[15:min(160, h), 15:min(240, w), :], axis=(0, 1))
    else:
        bg_rgb = np.array(bg_rgb, dtype=np.float32)

    d_euclid = np.sqrt(np.sum((arr - bg_rgb.reshape((1, 1, 3))) ** 2, axis=2))
    if warm_olive_key:
        olive_tint = arr[:, :, 0] - arr[:, :, 2]
        cand = (d_euclid < dist_thresh) & (olive_tint > 6.0)
    else:
        cand = d_euclid < dist_thresh

    # Fast 1/2-scale BFS from open top/left/right borders
    sw, sh = max(1, w // 2), max(1, h // 2)
    small_cand = np.asarray(
        Image.fromarray(np.where(cand, 255, 0).astype(np.uint8)).resize((sw, sh), Image.Resampling.NEAREST)
    ) > 128
    ext_s = np.zeros((sh, sw), dtype=bool)
    q = deque()
    for sx in range(sw):
        if small_cand[0, sx]:
            ext_s[0, sx] = True
            q.append((0, sx))
    for sy in range(sh):
        for sx in (0, sw - 1):
            if small_cand[sy, sx] and not ext_s[sy, sx]:
                ext_s[sy, sx] = True
                q.append((sy, sx))
    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < sh and 0 <= nx < sw and small_cand[ny, nx] and not ext_s[ny, nx]:
                ext_s[ny, nx] = True
                q.append((ny, nx))

    ext_bg = np.asarray(
        Image.fromarray(np.where(ext_s, 255, 0).astype(np.uint8)).resize((w, h), Image.Resampling.BILINEAR)
    ) > 128

    alpha = np.where(ext_bg, 0.0, 1.0).astype(np.float32)
    a_blur = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), dtype=np.float32) / 255.0
    alpha = np.where(ext_bg, 0.0, np.clip(a_blur * 1.25, 0.0, 1.0))

    # Edge despill toward neutral dark ink so zero background halo shows on dark city plates
    edge = (alpha > 0.0) & (alpha < 0.95)
    out_rgb = arr.copy()
    if np.any(edge):
        wk = alpha[edge][:, None]
        out_rgb[edge] = out_rgb[edge] * wk + np.array([14.0, 15.0, 18.0]) * (1.0 - wk)

    return Image.fromarray(np.dstack([np.clip(out_rgb, 0, 255).astype(np.uint8), (alpha * 255).astype(np.uint8)]), "RGBA")


def main():
    parser = argparse.ArgumentParser(description="Extract watertight RGBA cels from flat-background PNG/JPG frames via border BFS.")
    parser.add_argument("--in-dir", required=True, help="Directory containing sliced flat-BG frames")
    parser.add_argument("--out-dir", required=True, help="Output directory for RGBA PNG cels")
    parser.add_argument("--dist-thresh", type=float, default=14.0, help="Euclidean RGB distance threshold to BG")
    parser.add_argument("--warm-olive-key", action="store_true", help="Enable R-B chromatic guard for warm-olive BG vs cool charcoal clothing")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    for fn in sorted(os.listdir(args.in_dir)):
        if fn.lower().endswith((".png", ".jpg", ".jpeg")):
            im = Image.open(os.path.join(args.in_dir, fn))
            rgba = extract_cel_bfs(im, dist_thresh=args.dist_thresh, warm_olive_key=args.warm_olive_key)
            out_p = os.path.join(args.out_dir, os.path.splitext(fn)[0] + ".png")
            rgba.save(out_p)
            print("Extracted RGBA cel:", out_p)


if __name__ == "__main__":
    main()
