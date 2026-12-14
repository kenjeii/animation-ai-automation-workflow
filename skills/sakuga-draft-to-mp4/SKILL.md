---
name: sakuga-draft-to-mp4
description: >-
  Convert a hand-drawn 2D rough animation / sakuga draft MP4 into a finished,
  rhythm-locked anime MP4 via two distinct production paths: (Path A) Gemini /
  Nano Banana 3 frame-by-frame cel clean-up (2x2/1x2 painting, 50/50 geometric
  sakuga VFX, watertight BFS RGBA matting, steady CRF-14 code-as-timeline
  compositing) for 100% 1:1 physics and forced-perspective lock; or (Path B)
  Meta Muse AI native video generation using 10-second original rhythm MP4 chunks
  paired with a mandatory per-message 4-panel Master Character & Style Lock Sheet
  and last-frame continuity handoff for fluid cinematic multi-act 2D anime videos.
---

# Sakuga Draft to MP4 Pipeline (Dual-Path Architecture)

Transform a hand-drawn rough animation draft (`.mp4`) into a polished 2D anime `.mp4` using the production path that best fits the shot:

| Production Path | Engine | Best For | Strength / Tradeoff |
|---|---|---|---|
| **Path A — Frame-by-Frame Cel Clean-Up** *(Default for Action / Tight Perspective)* | **Gemini / Nano Banana 3** (`image-generator` or Gemini Web) + Python `-crf 14` Compositor | Short high-octane battle cuts (2–6s), extreme forced perspective, impact frames, strict 1:1 pose/cut fidelity | **100% 1:1 perspective, pose, and timing lock**; zero AI drift. Requires painting keyframes per cut. |
| **Path B — Muse AI Native Rhythm-Locked Video** *(Adopted for Long Cinematic / Atmospheric Sequences)* | **Meta Muse AI (`https://muse.ai/`)** via built-in browser auto-upload | Longer multi-act cinematic sequences (10–20s+), ultra-fine theatrical linework, flowing robes/hair/smoke/lightning motion | **Native fluid 2D animation motion & theatrical style** in 10s chunks (auto-stitched to 20s+). Slightly looser on extreme forced perspective than Path A; requires user to click `... → 儲存` in browser pane to save native MP4s (sandbox blocks `blob:` auto-downloads). |

> [!IMPORTANT]
> **Why NOT feed a single static image to generic Image-to-Video (I2V)?**
> Single-image I2V ignores the animator's motion timing and invents its own choreography. **Path A** locks structure frame-by-frame via Gemini/Nano Banana 3 cel clean-up, while **Path B** feeds the actual **10-second original rough draft `.mp4`** + a **4-panel Master Character & Style Lock Sheet** together into **Muse AI** so Muse reads the original cut rhythm directly!

## Core Art & VFX Rules (Always Apply)

1. **50/50 Balanced VFX Rule & Sakuga Geometric Impact Vocabulary:**
   - Do **not** trace accidental blunt/rounded draft brush tips literally, AND do **not** over-soften VFX into overly tame/polished ribbons.
   - Strike a **50% / 50% compromise**: give **50% weight to the animator's raw hand-drawn draft VFX** (preserving the bold jagged silhouette, chunky directional energy mass, and aggressive sakuga punch) and **50% weight to natural anime sharpening** (hard-edged flat color blocks, razor-sharp tapered leading tips, crisp black ink borders, zero soft blur/glow).
   - **Signature Sakuga Impact Motifs (Art Generation ONLY — NO Fake Compositor Overlays):** Actively build VFX, shockwaves, and impact frames out of **tapered kinetic ink lines (線條)**, **sharp angular triangular wedges/contours (三角形輪廓)**, and **tiny crisp cubic/rectangular debris & spark blocks (細小的方塊 — Yutapon-style cubes)** rather than soft round particles or airbrush smoke — strictly inside the **generated 2D cel artwork**; **NEVER** draw fake programmatic Python/PIL particles, triangles, or squares on top of painted frames during compositing!
   - Keep **character poses, screen positions, camera angles, and timing** 1:1 locked to the draft.
2. **Refined Ultra-Fine Theatrical Flat-Cel & Deeper Near-Black Base Discipline:**
   - Default to **ultra-fine, razor-delicate thin Japanese theatrical anime linework** (fine technical/genga pen lines in subtle dark charcoal `#1A1C22` — avoid thick black comic/marker borders) + **100% flat solid cel color fills** (*Sonny Boy* refined flat-cel aesthetic) — zero soft airbrush gradients, zero glossy 3D shading, zero muddy volumetric smoke.
   - To keep lines genuinely fine and theatrical: use **`1×2` or `1×1` full-frame** layouts for hero shots/close-ups (instead of squeezing 4 panels into `2×2` where upscaling doubles line thickness), and fade thick rough draft marker lines to ~40% faint grey blueprint opacity in input grids.
   - Use a **deeper obsidian near-black primary background base (`#0A0B0E` / `#0D0E12`)** so characters, delicate linework, and bright VFX pop with maximum contrast.
   - **Continuous Dimmed Terrain/City BG Layer:** Whenever a draft contains a pure terrain/city establishing frame (e.g., `f000`), always composite it **darkened (`~25%–38%` brightness)** continuously behind the entire action sequence via watertight RGBA character matting — never show it for just 1 frame and drop it.
3. **Smart Selective In-Betweening Rule (Long Holds & Missing Transitions):**
   - Animators often use long static holds (e.g., `6–12f+` on one drawing) or sparse jumps in rough drafts to save drawing time.
   - Distinguish **intentional dramatic Ma pauses** (brief 2–4f tension freezes before an impact/detonation — keep crisp & still) from **draft shortcut holds / large pose gaps** that visibly need higher frame rate. When a long hold or large motion gap clearly benefits from extra drawings (coat/hair wind flutter, energy buildup, or a missing transition pose), proactively generate selective in-between keyframes while preserving the exact total shot duration and cut timings.
4. **Single Unified Project Context (`PROJECT_SETUP.md`):**
   - Store the locked color hex palette, character mappings, frame-by-frame timeline, and batch plan in one `PROJECT_SETUP.md` file inside the project folder so multi-part continuations stay 100% consistent.

## Prerequisites

- Python 3.10+ with `pillow`, `numpy`, and `imageio-ffmpeg` (bundled `ffmpeg` executable — no separate system install required).
- An image generation backend for 2×2 cel clean-up: built-in `image-generator`, **Gemini Web (Nano Banana 3)** in a single persistent chat session, or an image API (`google-genai`).

## Path A — End-to-End Workflow (Gemini / Nano Banana 3 Frame-by-Frame Cel Clean-Up)

*(Use Path A when 100% 1:1 perspective, forced perspective, and exact pose/timing lock are top priority.)*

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
- **Zero Synthetic Camera Shake / Exaggerated Motion (User Preference):** Keep compositing framing **100% steady and locked (`scale = 1.0`, zero synthetic `shake`, zero exaggerated zoom/pan)** so the user can perform all camera motion cleanly in their own post-production editor (Premiere / AE / DaVinci).
- **Continuous Dimmed Terrain/City BG Plates:** Paint detected pure terrain/city frames once and composite them darkened (`~25%–38%` brightness) continuously behind the action sequence via watertight RGBA character cels (`0%` background flicker).
- **Clean Draft VFX Thresholding (When Bridging Unpainted Interstitials):** On dark-grey drafts with brown-red character fills, threshold bright attack rays strictly (`R > 175` and `R - max(G,B) > 95`) so character body fills are never misclassified as slash VFX.
- **No Fake Programmatic Overlay Particles:** Never draw synthetic PIL/Python particles, speed lines, squares, or triangles over finished cel frames during compositing.
- **High-Bitrate Crisp Linework Encoding (`-crf 14`):** Always encode MP4 outputs with `output_params=["-crf", "14", "-preset", "slow"]` (never rely on low default bitrates!) and always use native full-resolution image outputs (never upscaled browser screenshots) so ultra-fine theatrical linework stays razor-sharp.
- **Chunk Long Drafts (> 6s) into Per-Act Clips:** Never try to compress a 15–25s multi-act draft into 3–4 grids at once (which destroys frame rate and motion density). Split long drafts into 2–5s single-act clips first, finish & QA each act 1:1 with full keyframe density, then concatenate.

### Stage 5: Mandatory Visual Auto-QA Loop
Never deliver without inspecting the rendered outputs:
1. Open the rendered key-moment QA sheet, `<prefix>_full.mp4`, and `<prefix>_side_by_side_loop3x.mp4` via `read_file`.
2. Check for:
   - Background cutout leaks or unmasked solid boxes hiding the city BG plate
   - Color-threshold false positives (e.g., brown character fills accidentally tinted as red VFX)
   - Blunt/blobby VFX shapes that should be sharper and more tapered
   - A/V sync alignment between major slashes/impact frames and SFX waveform spikes
3. Fix any detected artifact in the script or re-generate only the defective frame/batch, re-run compositing, and re-verify before final delivery.

---

## Path B — End-to-End Workflow (Meta Muse AI Native Video Pipeline)

*(Use Path B when generating fluid, theatrical-linework 2D anime videos directly via **Meta Muse AI (`https://muse.ai/`)** while feeding the original draft MP4's rhythm — strictly distinct from Path A's Gemini image-generation pipeline.)*

### When to Choose Path B vs. Path A
- Choose **Path B (Muse Video)** for longer cinematic/atmospheric multi-act drafts (`10s–20s+`), flowing transformations (robes, hair, smoke, golden lightning), or when built-in Gemini image quota is cooling down.
- Do **NOT** use Muse's browser screenshot tool to capture `2×2` image grids for Path A compositing (browser screenshots cap at `1024×576`, reducing each quadrant to `~440×248`!). Use Muse specifically for **character/style concept exploration** OR **Path B native video generation**.

### Stage B1: Draft Analysis & Native 720p Square-Pixel 10-Second Rhythm Chunking
Muse AI has a **10-second single-clip video generation limit**. Never feed a 20s+ draft into a single 10s generation (Muse will compress and drop entire acts!).
1. Run `analyze_draft.py` (Stage 1) to map every exact cut timestamp (`0.0s`, `0.7s`, `2.4s`, etc.).
2. **TRUE 16:9 SQUARE-PIXEL CHUNKING (Anti-4:3 Stretch Rule):** **NEVER** downscale rhythm chunks to `854×480` (which creates non-square `SAR 1280:1281` and causes Muse to vertically stretch / horizontally squish characters like `4:3` inside `16:9`!). Always encode lightweight **native `1280×720` square-pixel (`SAR 1:1 / DAR 16:9`)** rhythm chunks (`-crf 27`, `~0.7–1.7 MB` each, `-an`) aligned cleanly to Act boundaries:
   ```powershell
   ffmpeg -y -ss 0 -t 10.0 -i draft.mp4 -vf "scale=1280:720,setsar=1,setdar=16/9" -c:v libx264 -crf 27 -preset fast -pix_fmt yuv420p -an rhythm_partA_720p.mp4
   ffmpeg -y -ss 10.25 -t 10.0 -i draft.mp4 -vf "scale=1280:720,setsar=1,setdar=16/9" -c:v libx264 -crf 27 -preset fast -pix_fmt yuv420p -an rhythm_partB_720p.mp4
   ```

### Stage B2: Build a Mandatory Per-Message 4-Panel Pure Flat-Cel Master Lock Sheet (`1920×1080`)
> [!CAUTION]
> **CRITICAL MUSE MEMORY & STYLE-HYGIENE RULES:**
> 1. **Per-Message Attachment Rule:** Muse's video generator **ONLY conditions reliably on files attached inside THAT SPECIFIC MESSAGE** — if you upload ONLY `rhythm_partX_720p.mp4`, Muse will forget character appearances and drift off-style!
> 2. **Pure Flat-Cel Reference Hygiene (ZERO Shaded Manga/Anime Pollution):** **NEVER** place heavily shaded/crosshatched manga art, watercolor illustrations, or glossy MAPPA screenshots into the Master Lock Sheet — even one shaded reference triggers Muse to abandon flat-cel and hallucinate airbrush shading, clouds, lens bloom, and realistic roof tiles! Always use **100% pure flat-cel character refs** (e.g., previously approved flat-cel frames from the project).
> 3. **Wide 16:9 Natural Proportions (Anti-4:3 Stretch):** Avoid tall narrow standing sheets squeezed into skinny vertical boxes; present character references in natural wide `16:9` framing with broad shoulders and natural anime head-to-body proportions.
> 4. **Clean Thread Rule:** If an existing Muse thread has accumulated off-style/shaded generations (clouds, roof tiles, invented cinematography), **ALWAYS start a brand-new Muse thread (`https://muse.ai/`)** — Muse's agentic planner strongly reuses prior generations in the same thread!

For **EACH** 10-second chunk (`Part A`, `Part B`, ...), assemble **ONE** `1920×1080` labeled 4-panel Master Lock Sheet (`partX_flatcel_lock.png`) containing:
- **Panel 1 (Top-Left) — Hero Character ONLY (100% Flat-Cel, Wide 16:9 Proportions):** Clean flat-cel hero refs with exact hair/coat hex colors and explicit negative isolation (`ZERO opponent tattoos/hair color`).
- **Panel 2 (Top-Right) — Opponent Character ONLY (100% Flat-Cel, Wide 16:9 Proportions):** Clean flat-cel opponent ref (NO crosshatched manga shading!).
- **Panel 3 (Bottom-Left) — Flat-Cel Graphic Palette Swatches & Hard Anti-Bug Rules:** Solid color swatches (`#0A0B0E` pitch-black void, `#7A0000`/`#C40000` solid flat crimson, `#242426` flat dark-grey grounded blocks/floor, etc.) + explicit written bans on invented camera moves, 4:3 stretching, character bleed, realistic scenery, and frozen floating rocks.
- **Panel 4 (Bottom-Right) — 2×2 Locked 1:1 Draft Camera Blueprint:** 4 actual raw frames extracted directly from `rhythm_partX_720p.mp4` labeled with timestamps so Muse visually traces the exact static cameras and minimalist graphic backgrounds (for **Part B+**, also reference Part A's approved flat-cel continuity!).

### Stage B3: Browser Auto-Upload & Strict 1:1 Rotoscope Dual-Attachment Prompting
1. Stage **BOTH** `partX_flatcel_lock.png` AND `rhythm_partX_720p.mp4` into `<Artifact Directory Path>/browser_sandbox/uploads/` (bundling into 2 files per chunk minimizes host upload confirmations!).
2. Drive `https://muse.ai/` via the `browser` subagent (`Model: "flash"`), uploading **BOTH files together in the same message** and using the **Path B Strict 1:1 Rotoscope & Flat-Cel Prompt Template** in [prompt-templates.md](./references/prompt-templates.md), enforcing **5 mandatory anti-drift locks**:
   - **Lock #1 — ZERO Invented Cinematography (1:1 Rotoscope Mode):** Explicitly forbid Muse from acting as a "Creative Director" — NO invented camera pans, zooms, orbits, tilts, or extra close-up portraits! Every static camera, cut timestamp, screen X/Y position, and scale MUST copy `rhythm_partX_720p.mp4` 1:1.
   - **Lock #2 — 100% Pure Flat-Cel (*Sonny Boy* / *Ping Pong*) & Zero Realistic Scenery:** Ultra-fine `#1A1C22` outlines + 100% flat solid cel fills. Explicitly ban MAPPA/TV-anime airbrush shading, gradients, 3D lighting, bloom, clouds, textured sky, Japanese roof tiles, and realistic buildings — keep the draft's exact abstract graphic backgrounds!
   - **Lock #3 — True 16:9 Natural Proportions (NO 4:3 Stretch):** Enforce natural broad shoulders and head-to-body ratio matching native `1280×720` square pixels.
   - **Lock #4 — Per-Shot Character Identity Isolation (ZERO Bleed):** For every timestamp range, explicitly state WHICH character is alone on screen (e.g., `3.90s–6.97s: KUSAKABE ONLY — dark-brown hair #2B1D14, 100% clean tan coat #B88954, ZERO tattoos/red hair`).
   - **Lock #5 — Grounded Terrain & Kinetic Debris (ZERO Static Frozen Floating Rocks):** Dark-grey monolith blocks are **SOLID GROUNDED TERRAIN RIDGES** anchored cleanly to the bottom of the frame; empty POV floors stay **100% clean**; shattered shards MUST move with fast kinetic motion, NEVER hovering frozen stationary in mid-air.
3. Wait patiently (`2–5 min`) until Muse renders the playable 10s `<video>` player.

### Stage B4: Visual Inspection, Native Saving & Stitching
1. Inspect 4 playback frames across the generated `<video>` player via `read_file` (verifying 16:9 proportions, flat-cel purity, zero character bleed, zero frozen floating debris, and 1:1 draft camera match — leaving the player open in the Muse tab for the user to watch live).
2. **Native MP4 Download Note:** Because browser sandbox blocks Muse's `blob:` auto-downloads (`failure: "interrupted"`), have the user click **`... → 儲存`** directly on the Muse video player (both the standalone 10s parts and Muse's auto-stitched `15–20s` combined cut if offered) to save the native full-resolution `1280×720` MP4s cleanly, then archive approved clips into the project's `refs/` / `output_muse/` folder.
