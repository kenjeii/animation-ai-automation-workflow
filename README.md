# Animation AI Automation Workflow (`sakuga-draft-to-mp4`)

An agentic **Skill + Python pipeline** for turning hand-drawn 2D rough animation / sakuga drafts (`.mp4`) into finished, rhythm-locked anime `.mp4` videos — **preserving 100% of the animator's original physics, timing, impact frames, and camera cuts** without AI video models overwriting your choreography or adding muddy "AI shading".

將手繪 2D 動畫草稿／作畫律表（`.mp4`）轉換成風格統一、**100% 鎖死原畫物理與節奏**的完整動畫 `.mp4` 的自動化 AI Agent Skill 與程式化剪輯管線。

---

## Why This Workflow? / 為什麼需要這套工作流？

- **Why single-image I2V fails on rough animation:** Feeding 1 keyframe to an Image-to-Video model throws away the animator's hand-drawn timing, arcs, and cuts.
- **Why raw V2V fails on minimalist drafts:** Fast sakuga drafts pack 15–20+ cuts and 1-frame impact frames into <10 seconds; sparse video sampling misses 90% of the choreography.
- **How this workflow solves both:**
  1. **Frame-by-Frame Extraction:** Analyzes every single unique drawing, cut point, color-coded VFX cue, and Black Impact Frame.
  2. **2×2 Same-Canvas Multi-Frame Cel Painting:** Packs 4 keyframes into a single native `16:9` (`1920×1080`) 2×2 grid so spatial self-attention acts as pseudo-temporal attention — locking character design, ink weight, and flat palette across frames (supports optional **1-frame overlapping sliding window** for cross-batch continuity).
  3. **Layered Flat-Cel Separation (*Sonny Boy* × *Ping Pong* aesthetic):** Separates static **BG** (2-color abstract city/sky, 0% flicker), clean-line **FG Cel**, and crisp flat-color **VFX** (zero muddy AI gradients).
  4. **Code-as-Timeline Compositing (`11 fps → 22 fps`):** Keeps animator's on-twos cel timing while running camera shakes, punch-zooms, double-beat black/white impact frames, Ma silence holds, and procedural frame-locked battle SFX at 2× frame rate.
  5. **Closed-Loop Visual QA:** Generates both full-screen `720p` and `1:1` side-by-side sync verification MP4s for automated inspection and targeted frame fixes.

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

## Showcase / 實測範例（*Sonny Boy* × *Ping Pong* Flat-Cel Style）

### 2×2 Same-Canvas Multi-Frame Clean-Up (Batch 1)
![2x2 Same-Canvas Clean-Up](assets/batch1_sonnyboy.jpg)

### 24 Auto-Sliced Consistent Keyframes Across 18 Cuts
![24 Sliced Keyframes](assets/sonnyboy_24frames.png)

---

## Repository Structure / 目錄結構

```text
animation-ai-automation-workflow/
├── README.md
├── requirements.txt
├── assets/
│   ├── batch1_sonnyboy.jpg
│   └── sonnyboy_24frames.png
└── skills/
    └── sakuga-draft-to-mp4/
        ├── SKILL.md                      # Main Agent Skill instructions
        ├── references/
        │   └── prompt-templates.md       # Copy-paste prompts (Sonny Boy, Continuation, Overlap, Chroma-Key)
        └── scripts/
            ├── analyze_draft.py          # Frame-by-frame analysis & contact sheet generator
            ├── build_2x2_batches.py      # 16:9 2×2 batch grid builder (--overlap supported)
            ├── slice_batches.py          # Automated 2×2 grid slicer to 1280×720 PNGs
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

## Standalone CLI Usage / 獨立指令用法

```bash
# 1. Analyze rough draft MP4 frame-by-frame
python skills/sakuga-draft-to-mp4/scripts/analyze_draft.py \
  --video draft.mp4 --out ./work/analysis

# 2. Build 16:9 2x2 keyframe grids (add --overlap for 1-frame sliding-window anchor)
python skills/sakuga-draft-to-mp4/scripts/build_2x2_batches.py \
  --video draft.mp4 --out ./work/batches --auto-count 24 --overlap

# 3. Paint grids using prompts in skills/sakuga-draft-to-mp4/references/prompt-templates.md
#    then slice each returned 2x2 grid into 1280x720 frames:
python skills/sakuga-draft-to-mp4/scripts/slice_batches.py \
  --layout ./work/batches/batch_layout.json \
  --batch batch01 --image generated_batch01.jpg --out ./work/sliced_frames

# 4. Composite full 720p MP4 + 1:1 side-by-side sync verification MP4 with procedural SFX
python skills/sakuga-draft-to-mp4/scripts/composite_sakuga.py \
  --video draft.mp4 \
  --sliced-dir ./work/sliced_frames \
  --out-dir ./work/output
```
