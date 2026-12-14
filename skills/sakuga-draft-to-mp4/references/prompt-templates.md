# Prompt Templates for 2×2 Same-Canvas Cel Clean-Up

> **Universal 50/50 Balanced VFX & Geometric Impact Clause (Include in ALL VFX Prompts):**
> *"For all energy effects and impacts (slashes, lightning, speed trails, bursts), use a 50/50 balance: give 50% weight to the animator's raw hand-drawn draft VFX (preserving the bold, aggressive, jagged hand-drawn silhouette and chunky energy mass — do NOT soften or smooth them into tame generic ribbons) and 50% weight to natural anime sharpening (hard-edged flat cel fills, crisp black ink outlines, zero soft glow). Build impact bursts and energy breakup explicitly from classic 2D sakuga geometric motifs: fierce tapered kinetic ink lines, razor-sharp angular triangular contours/wedges, and tiny crisp cubic/rectangular debris & spark blocks (Yutapon-style flat squares/cubes)."*

---

## 1. High-Contrast Near-Black Charcoal Grey Style (Recommended for Dramatic Battle Sakuga)

Use for **Batch 1 calibration** (lock character designs + near-black dark grey architectural palette):

```text
Generate a single 16:9 image preserving the EXACT 2x2 four-panel storyboard grid layout of Reference 2 (thin black dividing cross in the center, NO text, NO labels, NO UI buttons).

Reference 1 (STYLE PALETTE + CHARACTER BIBLE): <visual_bible_ref.png>
Reference 2 (EXACT 2x2 POSE & COMPOSITION BLUEPRINT): <batch1.png>

CRITICAL STYLE & VFX RULES:
- **ULTRA-FINE THEATRICAL LINEWORK:** Ultra-fine, razor-delicate, crisp thin Japanese theatrical anime pen lines (subtle dark charcoal `#1A1C22` fine genga linework — ignore the thick rough marker stroke weight of Reference 2 and DO NOT draw heavy thick black comic borders!) + 100% FLAT SOLID CEL COLOR FILLS (zero soft airbrush gradients, zero 3D shading, zero AI plastic glow).
- **DEEPER OBSIDIAN NEAR-BLACK ENVIRONMENT:** Primary sky/void in deep obsidian near-black (`#0A0B0E` / `#0D0E12`); ruined architecture/rubble in strictly flat 2-tone dark charcoal blocks (`#1A1C22` / `#2B2E36`) with minimal shading so foreground characters, fine linework, and VFX pop sharply.
- CHARACTERS: Match each character's exact design, clothing colors, screen placement, scale, and pose 1-to-1 to Reference 2.
- SHARP TAPERED VFX RULE: Rough draft VFX lines (slashes, lightning, energy bursts) may look blunt or rounded — do NOT trace blunt ends literally; use them strictly for trajectory, timing, and placement, and render razor-sharp, tapered, authentic Japanese anime VFX (vivid flat crimson #C93424, blazing amber-gold #E8A328, pale cream-yellow blast #EFE2A6 / #FFF3C4) with crisp ink borders!

Panel-by-panel breakdown:
- TOP-LEFT: <panel 1 pose & VFX>
- TOP-RIGHT: <panel 2 pose & VFX>
- BOTTOM-LEFT: <panel 3 pose & VFX>
- BOTTOM-RIGHT: <panel 4 pose & VFX>
```

---

## 2. Pure City / Ruined Architecture Background Plate (Zero Characters)

Use when painting a detected **pure city background frame** (e.g. establishing overpass or rubble canyon) for 0%-flicker layered compositing:

```text
Generate a single full-bleed 16:9 2D anime background plate (NO characters, NO VFX, NO borders, NO text) matching the EXACT architectural composition and camera angle of Reference 2, rendered in the EXACT same crisp black-ink & flat-cel architectural illustration style as Reference 1.

Reference 1 (LOCKED ARCHITECTURAL LINEWORK & PALETTE): <existing_city_plate.jpg>
Reference 2 (PURE CITY DRAFT FRAME): <pure_city_draft.png>

Rules:
- High-contrast near-black charcoal grey palette (#131416 sky/deep shadows, #26282E and #383B42 flat dark concrete faces, #0B0C0E crisp black ink lines).
- Zero characters, zero glowing neon lights, zero soft airbrush fog.
```

---

## 3. Sonny Boy × Ping Pong Pale-Sky Flat-Cel Style (Batch 1 Calibration)

```text
請將這張 2x2 四宮格動畫草稿，嚴格保持原本的 2x2 四宮格排版（16:9 橫向、保留細黑十字分隔線、不要任何文字或編號），重繪成日本風格化 2D 動畫《漂流少年 Sonny Boy》結合《乒乓 Ping Pong the Animation》的美術風格：

1. 勾線與上色原則（極重要）：
   - 人物與物體使用乾淨、俐落、富有手繪表現力的黑色墨線勾邊（Clean crisp black ink outlines）。
   - 全畫面採用「純平面色塊（100% Flat solid color fills）」，嚴禁過度陰影、嚴禁柔邊噴槍漸層、嚴禁 AI 感發光濾鏡、嚴禁寫實光影或寫實煙霧。
   - **特效銳利化規則**：草稿中的手繪特效線條可能較圓鈍，不需要死板 1:1 描摹圓鈍邊緣，只需遵循其軌跡、方向與位置，正常渲染出日本戰鬥動畫應有的銳利收尖刀光、電弧與爆裂特效（紅 #E62E2D、金 #FFC72C、紫 #9B30FF）配俐落黑邊。

2. 極簡抽象兩色背景（四格背景必須完全一致）：
   - 天空：單一純色淺冷灰藍（#DCE4EC），不要畫雲朵或複雜天空。
   - 底部 25% 遠景城市／高架橋剪影：單一純色灰靛藍（#2E3B4E），僅用極簡乾淨的直線幾何輪廓勾勒出抽象城市與橋面，不畫窗戶細節、不畫瓦礫、不畫火焰。

3. 人物設計與嚴格姿態鎖定：
   - 每一格中角色的畫面位置、大小比例與動作姿態，必須 100% 嚴格對應原草稿該格的動作：
     * 左上：<描述第 1 格姿態與特效>
     * 右上：<描述第 2 格姿態與特效>
     * 左下：<描述第 3 格姿態與特效>
     * 右下：<描述第 4 格姿態與特效>
```

---

## 4. Continuation & Overlapping Sliding-Window Anchor Prompts

### Standard Continuation (Same Chat Thread or Passing Batch 1 as Ref 1)
```text
請完全延續上一張圖（Reference 1）的畫風、完全相同的角色造型、線條粗細、100% 純平面無陰影上色與統一背景底色，嚴格維持 2x2 四宮格（16:9、細黑十字分隔、無文字）。草稿特效線條僅作軌跡與位置參考，請正常渲染出銳利收尖的日系戰鬥動畫特效：
- 左上：<描述第 1 格>
- 右上：<描述第 2 格>
- 左下：<描述第 3 格>
- 右下：<描述第 4 格>
```

### Overlapping Sliding-Window Anchor Batch (Ultra-Low Cross-Batch Flicker)
```text
左上角已經是定稿完成的參考原畫，請「原封不動完全保留左上角的畫風、線寬、配色、角色造型與背景」，嚴格維持 2x2 四宮格排版（16:9、無文字），用完全一致的筆觸與 100% 純平面無陰影上色，補完右上、左下、右下這 3 格草稿（特效請正常渲染出銳利收尖的動畫質感，不照抄草稿圓鈍筆觸）：
- 左上：保持原樣（鎖定參考格）。
- 右上：<描述第 2 格>
- 左下：<描述第 3 格>
- 右下：<描述第 4 格>
```

---

## 5. Pure Character Cel Separation Mode (Uniform Dark Void / Chroma Key BG)

Use when generating standalone character frames to composite over a separate City Background Plate via border-seeded BFS flood-fill matting:

```text
Generate a single full-bleed 16:9 flat-cel keyframe (or 2x2 grid) with NO borders and NO text.
- Background MUST be 100% UNIFORM FLAT SOLID NEAR-BLACK CHARCOAL GREY (#16181D) across the entire open area (ZERO buildings, ZERO clouds, ZERO gradients) so we can cleanly extract a watertight RGBA character cel via border flood-fill!
- Render the character(s) and immediate foreground prop (e.g., rooftop ledge) in crisp closed black ink outlines (#0B0C0E) and 100% flat cel fills matching Reference 1.
- For any VFX sparks/slashes, follow the draft's trajectory and render razor-sharp tapered anime effects (do not copy blunt rough brush ends).
```

---

## 6. Path B — Meta Muse AI Native 10-Second Strict 1:1 Rotoscope & Flat-Cel Video Template

**MANDATORY ATTACHMENTS IN THE EXACT SAME MUSE MESSAGE (2 files):**
1. `partX_flatcel_lock.png` — `1920×1080` 4-panel Pure Flat-Cel Master Lock Sheet (Panel 1 = Hero ONLY in pure flat-cel wide 16:9, Panel 2 = Opponent ONLY in pure flat-cel wide 16:9 with ZERO crosshatched manga shading, Panel 3 = Flat color hex swatches & anti-bug rules, Panel 4 = 2×2 raw draft camera frames).
2. `rhythm_partX_720p.mp4` — Exact `<=10.0s` original draft MP4 chunk encoded at **native square-pixel `1280×720` (`SAR 1:1 / DAR 16:9`, `-crf 27`, `-an`)** — NEVER `480p` non-square SAR!

> **Clean Thread Rule:** If an existing Muse thread has already generated heavily shaded anime/clouds/roof-tiles or invented camera moves, **ALWAYS open a brand-new Muse thread** before sending this prompt.

```text
STRICT 1:1 VIDEO-TO-VIDEO ROTOSCOPE & PURE FLAT-CEL STYLE TRANSFER — DO NOT INVENT CAMERA MOVES OR REALISTIC SCENERY!

Attach reference #1 (`partX_flatcel_lock.png`) = 100% pure flat-cel character, proportion & graphic style lock sheet.
Attach reference #2 (`rhythm_partX_720p.mp4`) = LOCKED native 1280x720 square-pixel animatic timing, framing, and camera blueprint.

CRITICAL RULE #1 — ZERO INVENTED CINEMATOGRAPHY (1:1 CAMERA LOCK):
- Treat `rhythm_partX_720p.mp4` as a LOCKED pixel-accurate rotoscope animatic.
- DO NOT infer, invent, or redesign ANY camera angle, pan, tilt, orbit, zoom, or extra close-up portrait!
- Every single cut timestamp, static camera lock, character X/Y screen position, scale, and silhouette MUST copy `rhythm_partX_720p.mp4` 1:1.

CRITICAL RULE #2 — 100% PURE FLAT-CEL GRAPHIC STYLE (Sonny Boy / Ping Pong the Animation):
- Render ONLY with ultra-fine dark ink outlines (`#1A1C22`) and 100% FLAT SOLID CEL COLOR FILLS matching Panels 1, 2, 3 of `partX_flatcel_lock.png`.
- STRICTLY FORBIDDEN (ZERO TOLERANCE): NO MAPPA/TV-anime airbrush shading, NO gradients, NO 3D lighting, NO volumetric glow/bloom, NO lens flare, NO clouds, NO textured skies, NO Japanese roof tiles, NO realistic buildings or architectural walls!
- Keep the draft's EXACT minimalist graphic backgrounds (solid `#0A0B0E` pitch-black void, solid flat `#7A0000`/`#C40000` crimson void/corridor, crisp thin white perspective lines, flat `#242426` dark-grey geometric blocks/floor).

CRITICAL RULE #3 — TRUE 16:9 NATURAL HUMAN PROPORTIONS (NO 4:3 VERTICAL STRETCHING):
- Render STRICTLY true 16:9 square-pixel anatomy matching Panels 1 & 2: natural broad shoulders, natural head-to-body ratio, ZERO vertical elongation or horizontal squeezing!

CRITICAL RULE #4 — PER-SHOT CHARACTER IDENTITY ISOLATION (ZERO CHARACTER BLEED):
- Explicitly lock WHO appears in each beat and forbid trait bleeding:
  - <Hero color marker> = <Hero Name> (Panel 1: exact hair hex, 100% CLEAN outfit with ZERO opponent tattoos/symbols/hair color).
  - <Opponent color marker> = <Opponent Name> (Panel 2: exact hair/tattoo/outfit hex, ZERO crosshatched shading).

CRITICAL RULE #5 — GROUNDED TERRAIN & KINETIC DEBRIS (ZERO STATIC FLOATING ROCKS):
- Any dark-grey geometric blocks MUST be SOLID GROUNDED TERRAIN RIDGES anchored cleanly to the bottom of the frame.
- Empty floors/corridors MUST stay 100% CLEAN with ZERO rocks or debris shards hovering frozen/stationary in mid-air!
- Impact/shatter shards MUST fly rapidly with sharp flat geometric triangles/polygons/cubes (fast kinetic motion, never frozen in air).

LOCKED 1:1 SHOT-BY-SHOT TIMELINE (MATCH `rhythm_partX_720p.mp4` EXACTLY):
- 0.00s–X.XXs: [STATIC CAMERA] <Who is ALONE on screen, exact screen X/Y position, flat graphic BG, exact action>
- X.XXs–Y.YYs: [STATIC CAMERA] <Who is on screen, exact cut & flat geometric VFX>
- Y.YYs–10.00s: [STATIC CAMERA] <Exact ending composition & continuity anchor for next chunk>

Output: <duration> 16:9 (1280x720) silent 2D pure flat-cel animation video, true 16:9 natural proportions, 1:1 locked to `rhythm_partX_720p.mp4`.
```
