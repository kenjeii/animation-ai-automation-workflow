# Animation AI Automation Workflow (`sakuga-draft-to-mp4`)

An agentic **Skill + Python pipeline** for turning hand-drawn 2D rough animation / sakuga drafts (`.mp4`) into finished, rhythm-locked anime `.mp4` videos — **preserving 100% of the animator's original physics, timing, impact frames, and camera cuts** without AI video models overwriting your choreography or adding muddy "AI shading".

將手繪 2D 動畫草稿／作畫律表（`.mp4`）轉換成風格統一、**100% 鎖死原畫物理與節奏**的完整動畫 `.mp4` 的自動化 AI Agent Skill 與程式化剪輯管線。

---

## Live 1:1 Rhythm-Locked Demo / 實機 1:1 同步對比演示

![Original Draft vs Sonny Boy x Ping Pong v2](assets/demo_side_by_side.gif)

### Compressed Video Demos & Narrated Tutorial / 輕量示範影片與完整教學

| Media | Style / Description | Size | Link |
|---|---|---|---|
| **Full Workflow Tutorial (中文旁白教學)** | 84s AI auto-edited motion-graphics tutorial with narration, subtitles & live showcase | `3.50 MB` | [workflow_tutorial_zh.mp4](assets/workflow_tutorial_zh.mp4) |
| **Sonny Boy × Ping Pong v2 (Full)** | Flat-cel clean ink + 2-color abstract BG + synced battle SFX (`22 fps`) | `0.92 MB` | [demo_sonnyboy_v2_full.mp4](assets/demo_sonnyboy_v2_full.mp4) |
| **Sonny Boy × Ping Pong v2 (1:1 Compare)** | Side-by-side sync verification against original rough draft | `0.87 MB` | [demo_sonnyboy_v2_side_by_side.mp4](assets/demo_sonnyboy_v2_side_by_side.mp4) |
| **JJK / MAPPA v1 (Style Contrast)** | Shaded dramatic anime composite (contrast against flat-cel v2) | `1.50 MB` | [demo_jjk_v1_full.mp4](assets/demo_jjk_v1_full.mp4) |
| **Sample Input Rough Draft (`1.mp4`)** | Original 9.45s `11 fps` 104-frame rough sakuga animation draft | `0.55 MB` | [demo_original_draft.mp4](assets/demo_original_draft.mp4) |

> **Tutorial Preview Sheet / 教學影片 9 鏡總覽：**
> ![Workflow Tutorial Preview](assets/tutorial_preview.jpg)

---

## Why This Workflow? / 為什麼需要這套工作流？

- **Why single-image I2V fails on rough animation:** Feeding 1 keyframe to an Image-to-Video model throws away the animator's hand-drawn timing, arcs, and cuts.
- **Why raw V2V fails on minimalist drafts:** Fast sakuga drafts pack 15–20+ cuts and 1-frame impact frames into <10 seconds; sparse video sampling misses 90% of the choreography.
- **How this workflow solves both:**
  1. **Frame-by-Frame Extraction:** Analyzes every single unique drawing, cut point, color-coded VFX cue, and Black Impact Frame.
  2. **2×2 Same-Canvas Multi-Frame Cel Painting & 50/50 Raw-Sharp Geometric VFX Rule:** Packs 4 keyframes into a single native `16:9` (`1920×1080`) 2×2 grid so spatial self-attention acts as pseudo-temporal attention — locking character design, ink weight, and flat palette across frames (supports cascade Batch-1 locking & optional **1-frame overlapping sliding window**). **VFX Rule:** Balance **50% raw aggressive hand-drawn draft VFX** (preserving bold jagged punch & chunky silhouette) with **50% razor-sharp anime sharpening**, actively building impact bursts from classic 2D sakuga geometric motifs (**tapered kinetic ink lines, angular triangular contours/wedges, and tiny crisp cubic/rectangular debris & spark blocks**).
  3. **Layered Flat-Cel Separation, Ultra-Flat Solid-Block BG & Smart Selective In-Betweening:** Auto-detects pure background/city frames in the draft, paints them once as `0%`-flicker plates using hard-edged 2-tone solid color blocks (zero muddy shading), extracts watertight `RGBA` character cels via **border-seeded BFS flood-fill + chromatic guard** (`extract_rgba_cels.py`), applies brightness-tiered darkening + 2.5D camera tracking, and proactively distinguishes intentional dramatic *Ma* pauses from rough-draft shortcut holds (`6–12f+`) to insert selective in-between frames while keeping exact cut timing locked.
  4. **Code-as-Timeline Compositing (`-crf 14` High-Bitrate, Steady & Silent by Default):** Keeps animator's exact timing with `scale = 1.0` steady framing (leaving all camera shakes/pans for user's post-production editor), `-crf 14` near-lossless encoding for ultra-fine `#1A1C22` theatrical linework on `#0A0B0E` obsidian void, and **silent video-only MP4s by default** to save compute unless audio/SFX is explicitly requested.
  5. **Closed-Loop Visual QA:** Generates both full-screen and `1:1` side-by-side sync verification MP4s for automated inspection and targeted frame fixes.
  6. **Dual-Path Production Support (Path A vs. Path B — Meta Muse AI Native Video):**
     - **Path A (Gemini / Nano Banana 3 Frame-by-Frame Cel Clean-Up):** Best for 2–6s high-octane action cuts requiring **100% 1:1 physics, pose, and forced-perspective lock**.
     - **Path B (Meta Muse AI Native 10s Strict 1:1 Rotoscope & Pure Flat-Cel Video Pipeline):** Best for 10–20s+ cinematic/graphic multi-act sequences — splits drafts into **native square-pixel `1280×720` (`SAR 1:1 / DAR 16:9`) 10.0s rhythm MP4 chunks** (preventing `4:3` vertical character stretching) paired with a **mandatory per-message 4-panel Pure Flat-Cel Master Lock Sheet** (zero shaded manga/anime pollution + 2×2 raw draft camera blueprint), **Clean Thread hygiene**, and **5 strict anti-drift locks**: (1) ZERO invented cinematography / 1:1 static camera lock, (2) 100% flat-cel graphic style (no clouds/roof-tiles/shading/bloom), (3) true 16:9 natural anatomy, (4) per-shot character identity isolation (zero trait bleed), and (5) grounded terrain & kinetic debris (zero frozen floating rocks).

---

## Architecture / 工作流架構

```mermaid
flowchart LR
    A["1. Rough Draft MP4<br/>(analyze_draft.py)"] --> B["2. 2×2 Same-Canvas Grids<br/>(build_2x2_batches.py)"]
    B --> C["3. Flat-Cel Clean-Up<br/>(Gemini / Image Model<br/>+ Overlapping Anchor)"]
    C --> D["4. Auto-Slice & Layer Split<br/>(slice_batches.py)<br/>BG + FG Cel + Flat VFX"]
    D --> E["5. Code-as-Timeline Editor<br/>(composite_sakuga.py)<br/>2x Camera + Impact Frames + SFX"]
    E --> F["6. Visual Auto-QA Loop<br/>Full MP4 + 1:1 Side-by-Side"]
    F -- "Fix seams / defective frames" --> D
```

---

## Visual Breakdown / 各階段視覺素材

### Stage 1 — 18-Cut Storyboard Analysis (`104 frames`)
![18-Cut Storyboard Analysis](assets/storyboard_18cuts.jpg)

### Stage 2 — 2×2 Same-Canvas Multi-Frame Clean-Up (`Batch 1`)
![2x2 Same-Canvas Clean-Up](assets/batch1_sonnyboy.jpg)

### Stage 3 — Spotless Clean BG Plate (`0% Flicker`) & 24 Auto-Sliced Keyframes
![Spotless Clean BG Plate](assets/sonnyboy_clean_bg.jpg)

![24 Sliced Keyframes](assets/sonnyboy_24frames.jpg)

---

## Repository Structure / 目錄結構

```text
animation-ai-automation-workflow/
├── README.md
├── requirements.txt
├── assets/
│   ├── demo_side_by_side.gif             # Auto-playing README comparison GIF (2.0 MB)
│   ├── workflow_tutorial_zh.mp4          # Narrated 84s workflow tutorial (3.5 MB)
│   ├── demo_sonnyboy_v2_full.mp4         # Flat-cel final demo with SFX (0.9 MB)
│   ├── demo_sonnyboy_v2_side_by_side.mp4 # 1:1 comparison demo with SFX (0.9 MB)
│   ├── demo_jjk_v1_full.mp4              # Shaded style contrast demo (1.5 MB)
│   ├── demo_original_draft.mp4           # Sample rough draft input (0.5 MB)
│   ├── batch1_sonnyboy.jpg               # 2×2 same-canvas sample (56 KB)
│   ├── sonnyboy_clean_bg.jpg             # Spotless BG plate (14 KB)
│   ├── sonnyboy_24frames.jpg             # All 24 sliced keyframes (234 KB)
│   ├── storyboard_18cuts.jpg             # 18-cut analysis board (240 KB)
│   └── tutorial_preview.jpg              # Tutorial 9-panel preview (191 KB)
└── skills/
    └── sakuga-draft-to-mp4/
        ├── SKILL.md                      # Main Agent Skill instructions
        ├── references/
        │   └── prompt-templates.md       # Copy-paste prompts (Sonny Boy, Continuation, Overlap, Chroma-Key)
        └── scripts/
            ├── analyze_draft.py          # Frame-by-frame analysis & contact sheet generator
            ├── build_2x2_batches.py      # 16:9 2×2 batch grid builder (--overlap supported)
            ├── slice_batches.py          # Automated 2×2 grid slicer to 1280×720 PNGs
            ├── extract_rgba_cels.py      # Watertight border-BFS + chromatic RGBA cel extractor
            └── composite_sakuga.py       # Rhythm-locked 2x-camera compositor + procedural SFX
```

---

## Installation / 安裝 Skill

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```
*(Note: `imageio-ffmpeg` bundles a standalone `ffmpeg` binary, so no separate system FFmpeg setup is required.)*

### 2. Install as an Antigravity Skill

- **Global (all workspaces):** Copy `skills/sakuga-draft-to-mp4` into `~/.gemini/config/skills/sakuga-draft-to-mp4`
- **Project-specific:** Copy `skills/sakuga-draft-to-mp4` into `<your-project>/.agents/skills/sakuga-draft-to-mp4`

Example (PowerShell on Windows):
```powershell
Copy-Item -Recurse -Force ".\skills\sakuga-draft-to-mp4" "$HOME\.gemini\config\skills\sakuga-draft-to-mp4"
```

---

## Quick Test with Included Sample Draft / 使用內附樣本草稿實測

```bash
# 1. Analyze sample rough draft MP4 frame-by-frame
python skills/sakuga-draft-to-mp4/scripts/analyze_draft.py \
  --video assets/demo_original_draft.mp4 --out ./work/analysis

# 2. Build 16:9 2x2 keyframe grids (add --overlap for 1-frame sliding-window anchor)
python skills/sakuga-draft-to-mp4/scripts/build_2x2_batches.py \
  --video assets/demo_original_draft.mp4 --out ./work/batches --auto-count 24 --overlap

# 3. Paint grids using prompts in skills/sakuga-draft-to-mp4/references/prompt-templates.md
#    then slice each returned 2x2 grid into 1280x720 frames:
python skills/sakuga-draft-to-mp4/scripts/slice_batches.py \
  --layout ./work/batches/batch_layout.json \
  --batch batch01 --image generated_batch01.jpg --out ./work/sliced_frames

# 4. Composite full 720p MP4 + 1:1 side-by-side sync verification MP4 with procedural SFX
python skills/sakuga-draft-to-mp4/scripts/composite_sakuga.py \
  --video assets/demo_original_draft.mp4 \
  --sliced-dir ./work/sliced_frames \
  --out-dir ./work/output
```
