---
name: sakuga-draft-to-mp4
description: >-
  Convert a hand-drawn 2D rough animation / sakuga draft MP4 into a finished,
  rhythm-locked anime MP4 while preserving 100% of the original physics, timing,
  and camera cuts. Uses frame-by-frame storyboard extraction, 2x2 same-canvas
  multi-frame cel painting (with optional overlapping anchor frames and
  Sonny Boy / Ping Pong flat-color BG/FG/VFX separation), automated slicing,
  code-as-timeline compositing with procedural battle SFX, and visual QA loops.
  Use when the user has a rough animation draft MP4 (not static storyboards)
  and wants to render it into a complete animated MP4 without AI video models
  overwriting their choreography or introducing AI over-shading.
---

# Sakuga Draft to MP4 Pipeline

Transform a hand-drawn rough animation draft (`.mp4`) into a polished 2D anime `.mp4` while preserving **100% of the animator's timing, physics arcs, impact frames, and camera cuts**.

> [!IMPORTANT]
> **Why NOT feed a rough animation directly to Image-to-Video (I2V)?**
> Single-image I2V models ignore the animator's motion frames and invent their own physics. This workflow locks structure to the original frames via **2×2 same-canvas multi-frame clean-up**, **BG / FG / VFX layer separation**, and **code-as-timeline compositing**.

## Prerequisites

- Python 3.10+ with `pillow`, `numpy`, and `imageio-ffmpeg` (bundles `ffmpeg` automatically — no separate system install required).
- An image generation backend for 2×2 cel clean-up: either **Gemini Web (Nano Banana 3)** in a single persistent chat session (recommended for zero-cost style lock across batches), or an image API (`google-genai`).

## End-to-End Workflow

*(Run script paths relative to this skill's directory, denoted `<skill_dir>` below.)*

### Stage 1: Frame-by-Frame Draft Analysis
Do **not** rely on 1 fps video sampling — fast sakuga drafts pack 10–20+ cuts and 1-frame impact frames into a few seconds.

1. Run [analyze_draft.py](./scripts/analyze_draft.py):
   ```bash
   python <skill_dir>/scripts/analyze_draft.py --video "<draft.mp4>" --out "<work_dir>/analysis"
   ```
2. Visually inspect all generated `sheet_*.png` contact sheets.
3. Map out:
   - Exact shot/cut boundaries (`f000`–`fNNN`)
   - Color-coded VFX cues (e.g., red slashes, gold lightning, purple energy)
   - Hold/Ma pause frames (minimalist silence beats) and 1-frame **Black Impact Frames** (`ink > 0.85`, high `diff_from_prev`).

### Stage 2: Layered Aesthetic Lock & 2×2 Same-Canvas Batching
Packing **4 keyframes into one native 16:9 (`1920×1080`) 2×2 grid** forces the model's spatial self-attention to act as pseudo-temporal attention, locking line weight, character proportions, and flat palette across frames simultaneously.

1. **Choose the layered aesthetic** (default recommended for zero "AI plastic shading" & minimal flicker):
   - **Sonny Boy × Ping Pong Flat-Cel Style**: crisp black ink outlines, 100% flat solid color fills, zero soft airbrush shadows/glows, minimalist 2-color abstract city/sky background (e.g., sky `#DCE4EC` + flat slate silhouette `#2E3B4E`), flat solid graphic VFX (`#E62E2D` red, `#FFC72C` gold, `#9B30FF` violet).
   - For maximum cross-batch temporal continuity on long continuous cuts, enable **Overlapping Sliding Window (`--overlap`)** where the previous batch's last finished frame sits in the top-left slot as a locked anchor.
   - For fixed-camera cuts, optionally separate **BG (1 static plate)**, **FG Cel (pure flat/chroma background)**, and **VFX (extracted cleanly from draft strokes)**.
2. Run [build_2x2_batches.py](./scripts/build_2x2_batches.py) with your selected frame groups (JSON or auto-spaced):
   ```bash
   python <skill_dir>/scripts/build_2x2_batches.py --video "<draft.mp4>" --out "<work_dir>/batches" --batches-json "<batches.json>"
   ```
3. Generate **Batch 1 first** to calibrate style using [prompt-templates.md](./references/prompt-templates.md).
   - If using **Gemini Web (Nano Banana 3)**, keep **all batches inside the exact same chat thread** so Gemini inherits Batch 1's exact character design, ink weight, and flat palette.

### Stage 3: Auto-Slicing & Spotless Clean BG Extraction
1. Slice every returned 2×2 grid back into clean `1280×720` frames (automatically trimming the central dividing cross) via [slice_batches.py](./scripts/slice_batches.py):
   ```bash
   python <skill_dir>/scripts/slice_batches.py --layout "<work_dir>/batches/batch_layout.json" --batch "<batch_name>" --image "<generated_grid.jpg>" --out "<work_dir>/sliced_frames"
   ```
2. Build or supply a **100% spotless character-free Clean BG Plate** (either generated directly as an empty BG frame, or stitched from non-overlapping clean zones of same-batch fixed-camera panels — avoid even-count pixel medians where two frames overlap).
3. **Validation**: Always inspect the sliced contact sheet and `clean_bg.png` visually before compositing.

### Stage 4: Rhythm-Locked Code-as-Timeline Compositing & Synced SFX
Run [composite_sakuga.py](./scripts/composite_sakuga.py) to produce both a full-screen 720p MP4 and a 1:1 side-by-side sync verification MP4:
```bash
python <skill_dir>/scripts/composite_sakuga.py --video "<draft.mp4>" --sliced-dir "<work_dir>/sliced_frames" --out-dir "<work_dir>/output" --clean-bg "<work_dir>/output/clean_bg.png"
```
Key compositing principles implemented in the script:
- **On-Twos Cel over On-Ones Camera (`FPS_OUT = 2 × FPS_SRC`)**: Every original draft frame maps to 2 output frames so the animator's exact timing is untouched while camera shakes, punch-zooms, and double-beat impact flashes run smoothly at 2× frame rate.
- **Flat Cel VFX Extraction (No Blurry Neon)**: For interstitial frames not yet individually painted, extract the raw draft's colored/black strokes, apply crisp ink outlines (`MaxFilter`) and exact flat palette fills (`#E62E2D`, `#FFC72C`, `#9B30FF`), and lay them over the locked `clean_bg` or `flat_sky`.
- **Programmatic Ma Silence & Black Impact Frames**: Detect or configure dark/inverted impact frames (`ink > 0.85`) for razor-sharp 1-subframe black + 1-subframe inverted-white flashes paired with dead-silence holds immediately preceding a sub-bass drop.
- **Frame-Accurate Procedural SFX**: Synthesize stereo 44.1 kHz WAV (`whoosh`, `slash`, `boom`, `zap`) anchored directly to `frame_index / FPS_SRC` and mux with `ffmpeg` (`-c:v copy -c:a aac`).

### Stage 5: Mandatory Visual Auto-QA Loop
Never deliver without inspecting the rendered outputs:
1. Open the rendered contact sheet, `clean_bg.png`, `<prefix>_full.mp4`, and `<prefix>_side_by_side.mp4`.
2. Check for:
   - Background stitching seams or leftover character/VFX specks on `clean_bg.png`
   - Anatomy defects or pose lock issues on painted frames
   - A/V sync alignment between major slashes/impact frames and SFX waveform spikes
3. Fix any detected artifact in the script or re-generate only the defective frame/batch, re-run compositing, and re-verify before final delivery.
