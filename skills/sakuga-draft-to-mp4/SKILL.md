---
name: sakuga-draft-to-mp4
description: >-
  Convert a hand-drawn 2D rough animation / sakuga draft MP4 into a finished,
  rhythm-locked anime MP4 while preserving 100% of the original physics, timing,
  and camera cuts. Uses frame-by-frame storyboard extraction, pure background-frame
  detection, 2x2 same-canvas multi-frame cel painting (with sharp tapered VFX
  rendering, optional overlapping anchor frames, and flat-color BG/FG/VFX layer
  separation), watertight BFS/chromatic RGBA matting, code-as-timeline compositing
  with brightness-tiered multi-city backgrounds and procedural battle SFX, and
  mandatory visual QA loops. Use when the user has a rough animation draft MP4
  (not static storyboards) and wants to render it into a complete animated MP4
  without AI video models overwriting their choreography or introducing AI over-shading.
---

# Sakuga Draft to MP4 Pipeline

Transform a hand-drawn rough animation draft (`.mp4`) into a polished 2D anime `.mp4` while preserving **100% of the animator's timing, physics arcs, impact frames, and camera cuts**.

> [!IMPORTANT]
> **Why NOT feed a rough animation directly to Image-to-Video (I2V)?**
> Single-image I2V models ignore the animator's motion frames and invent their own physics. This workflow locks structure to the original frames via **2×2 same-canvas multi-frame clean-up**, **BG / FG / VFX layer separation**, and **code-as-timeline compositing**.

## Core Art & VFX Rules (Always Apply)

1. **50/50 Balanced VFX Rule & Sakuga Geometric Impact Vocabulary:**
   - Do **not** trace accidental blunt/rounded draft brush tips literally, AND do **not** over-soften VFX into overly tame/polished ribbons.
   - Strike a **50% / 50% compromise**: give **50% weight to the animator's raw hand-drawn draft VFX** (preserving the bold jagged silhouette, chunky directional energy mass, and aggressive sakuga punch) and **50% weight to natural anime sharpening** (hard-edged flat color blocks, razor-sharp tapered leading tips, crisp black ink borders, zero soft blur/glow).
   - **Signature Sakuga Impact Motifs:** Actively build VFX, shockwaves, and impact frames out of **tapered kinetic ink lines (線條)**, **sharp angular triangular wedges/contours (三角形輪廓)**, and **tiny crisp cubic/rectangular debris & spark blocks (細小的方塊 — Yutapon-style cubes)** rather than soft round particles or airbrush smoke.
   - Keep **character poses, screen positions, camera angles, and timing** 1:1 locked to the draft.
2. **Flat-Cel Anti-AI-Plastic Discipline:**
   - Default to crisp black ink outlines + **100% flat solid cel color fills** (*Sonny Boy* / *Ping Pong* / Science SARU aesthetic) — zero soft airbrush gradients, zero glossy 3D shading, zero muddy volumetric smoke.
3. **Smart Selective In-Betweening Rule (Long Holds & Missing Transitions):**
   - Animators often use long static holds (e.g., `6–12f+` on one drawing) or sparse jumps in rough drafts to save drawing time.
   - Distinguish **intentional dramatic Ma pauses** (brief 2–4f tension freezes before an impact/detonation — keep crisp & still) from **draft shortcut holds / large pose gaps** that visibly need higher frame rate. When a long hold or large motion gap clearly benefits from extra drawings (coat/hair wind flutter, energy buildup, or a missing transition pose), proactively generate selective in-between keyframes while preserving the exact total shot duration and cut timings.
4. **Single Unified Project Context (`PROJECT_SETUP.md`):**
   - Store the locked color hex palette, character mappings, frame-by-frame timeline, and batch plan in one `PROJECT_SETUP.md` file inside the project folder so multi-part continuations stay 100% consistent.

## Prerequisites

- Python 3.10+ with `pillow`, `numpy`, and `imageio-ffmpeg` (bundled `ffmpeg` executable — no separate system install required).
- An image generation backend for 2×2 cel clean-up: built-in `image-generator`, **Gemini Web (Nano Banana 3)** in a single persistent chat session, or an image API (`google-genai`).

## End-to-End Workflow

### Stage 1: Frame-by-Frame Draft Analysis & Pure Background-Frame Detection
Do **not** rely on 1 fps video sampling — fast sakuga drafts pack 10–20+ cuts and 1-frame impact frames into a few seconds.

1. Run [analyze_draft.py](./scripts/analyze_draft.py):
   ```powershell
   python C:\Users\a2500\.gemini\config\skills\sakuga-draft-to-mp4\scripts\analyze_draft.py --video "<draft.mp4>" --out "<work_dir>/analysis"
   ```
2. Visually inspect all generated `sheet_*.png` contact sheets via `read_file`.
3. Explicitly identify:
   - **Pure Background / City-Only Frames** (frames containing only ruined architecture/scenery with zero characters or VFX) — paint these ONCE as dedicated high-contrast Clean BG Plates for the surrounding action shots!
   - Exact shot/cut boundaries (`f000`–`fNNN`) and held frames (`hold_frames`).
   - Color-coded VFX cues (e.g., red attacks, gold/amber speed trails, purple energy).
   - Hold/Ma pause frames (silence beats) and 1-frame **Black Impact Frames** (note: on dark-grey drafts, visually inspect `sheet_*.png` for pitch-black frames with bright radial star bursts since `ink` ratio alone may be `1.0` across all frames).

### Stage 2: Layered Aesthetic Lock & 2×2 Same-Canvas Batching
Packing **4 keyframes into one native 16:9 (`1920×1080`) 2×2 grid** forces the model's spatial self-attention to act as pseudo-temporal attention, locking line weight, character proportions, and flat palette across frames simultaneously.

1. **Choose the layered background & palette strategy:**
   - **High-Contrast Near-Black Charcoal Grey (Recommended for dramatic action):** Near-black sky (`#131416` / `#16181D`) + flat dark slate/graphite ruined architecture (`#26282E` / `#383B42`) so warm character coats, flesh tones, crimson slashes, and pale cream-gold blasts pop with maximum contrast.
   - **Minimalist 2-Color Sonny Boy Pale Sky:** Flat cool pale sky (`#DCE4EC`) + flat muted slate skyline (`#2E3B4E`).
   - **Cascade Style Lock:** Generate **Batch 1 first** (using a clean combined `visual_bible_ref.png`), visually QA it, then pass **finished Batch 1** as Reference 1 into Batches 2–N in parallel so line weight, character faces, and flat palette lock across the entire sequence.
   - For long continuous cuts, optionally enable **Overlapping Sliding Window (`--overlap`)** where the previous batch's last finished frame sits in the top-left slot as a locked anchor.
2. Run [build_2x2_batches.py](./scripts/build_2x2_batches.py) with your selected frame groups:
   ```powershell
   python C:\Users\a2500\.gemini\config\skills\sakuga-draft-to-mp4\scripts\build_2x2_batches.py --video "<draft.mp4>" --out "<work_dir>/batches" --batches-json "<batches.json>"
   ```
3. Use [prompt-templates.md](./references/prompt-templates.md) for all generation prompts (always including the **Sharp Tapered VFX Rule**).

### Stage 3: Auto-Slicing, Watertight RGBA Cel Matting & Clean BG Plates
1. Slice every returned 2×2 grid into clean `1280×720` frames (trimming the central dividing cross) via [slice_batches.py](./scripts/slice_batches.py):
   ```powershell
   python C:\Users\a2500\.gemini\config\skills\sakuga-draft-to-mp4\scripts\slice_batches.py --layout "<work_dir>/batches/batch_layout.json" --batch "<batch_name>" --image "<generated_grid.jpg>" --out "<work_dir>/sliced_frames"
   ```
2. **Watertight RGBA Foreground Extraction (for Multi-City / Dynamic BG Layering):**
   - Paint character cels on a 100% uniform flat void (`#16181D` or warm olive `#2E2C1F`).
   - Extract transparent `RGBA` cels using **border-seeded BFS flood-fill** (seeding from open top/left sky borders so closed black ink outlines seal dark trousers/shoes from holes!) combined with **chromatic separation** (e.g., `R - B` warm vs. cool tint) + edge despill.
   - Avoid naive single-pixel `ImageDraw.floodfill` or even-count pixel medians where moving characters overlap.
3. **Validation:** Inspect the sliced contact sheet, `rgba_cutout_qa.png`, and Clean BG Plate(s) via `read_file` before compositing.

### Stage 4: Rhythm-Locked Code-as-Timeline Compositing (Silent by Default)
Run [composite_sakuga.py](./scripts/composite_sakuga.py) (or a project-specific compositor script) to produce a full-screen 720p MP4, a 1:1 side-by-side sync MP4, and (for short <5s cuts) a `3×` looped side-by-side preview MP4.

Key compositing principles:
- **No Audio / SFX by Default (User Preference):** Do **NOT** synthesize or mux procedural SFX or voiceover by default—export **silent video-only MP4s** directly to save compute and avoid weak procedural audio, unless the user explicitly asks for audio.
- **On-Twos Cel over On-Ones Camera (`FPS_OUT = 2 × FPS_SRC`):** Every original draft frame maps to 2 output frames so the animator's exact timing is untouched while camera shakes, punch-zooms, and double-beat impact flashes run smoothly at 2× frame rate.
- **Brightness-Tiered Multi-City Backgrounds + 2.5D Tracking:** Keep establishing city shots at `80%–88%` brightness, darken BG plates to `38%–46%` behind character action so foregrounds pop cleanly, and dip to `20%–26%` during peak clashes/explosions; apply smooth eased 2.5D camera pan/tilt across wide city plates during aerial dodges & zig-zag dashes (`0%` background flicker).
- **Clean Draft VFX Thresholding (When Bridging Unpainted Interstitials):** On dark-grey drafts with brown-red character fills, threshold bright attack rays strictly (`R > 175` and `R - max(G,B) > 95`) so character body fills are never misclassified as slash VFX.
- **Programmatic Ma Holds & Double-Beat Impact Frames:** Pair `0.12s–0.36s` visual Ma holds with 2-subframe impact frames (`sub_i = 0` pitch-black `#0A0A0C` + crisp bright star/bolts; `sub_i = 1` pale cream `#EFE2A6` inverted flash).

### Stage 5: Mandatory Visual Auto-QA Loop
Never deliver without inspecting the rendered outputs:
1. Open the rendered key-moment QA sheet, `<prefix>_full.mp4`, and `<prefix>_side_by_side_loop3x.mp4` via `read_file`.
2. Check for:
   - Background cutout leaks or unmasked solid boxes hiding the city BG plate
   - Color-threshold false positives (e.g., brown character fills accidentally tinted as red VFX)
   - Blunt/blobby VFX shapes that should be sharper and more tapered
   - A/V sync alignment between major slashes/impact frames and SFX waveform spikes
3. Fix any detected artifact in the script or re-generate only the defective frame/batch, re-run compositing, and re-verify before final delivery.
