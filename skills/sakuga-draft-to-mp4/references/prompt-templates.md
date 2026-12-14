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

## 6. Path B — Meta Muse AI Native 10-Second Rhythm-Locked Video Template

**MANDATORY ATTACHMENTS IN THE EXACT SAME MUSE MESSAGE (2 files):**
1. `partX_master_ref.png` — 4-panel Master Character, Continuity & Style Lock Sheet (for Part B+, Panel 1 MUST be the final frame extracted from approved Part A!)
2. `rhythm_partX.mp4` — Exact 10.0-second original draft MP4 chunk (`480p`, `<1 MB`)

```text
請同時嚴格鎖定這次一起上傳的兩份附件，生成一支 10 秒 16:9 的 2D 日本動畫影片（Part X：第 N～M 幕）：
- **附件 1「partX_master_ref.png」＝ 100% 強制鎖定角色外觀、連戲與畫風聖經（絕對不可忘記角色長相或跑偏！）**：
  - 嚴格鎖定角色造型、五官特徵、髮型、服裝配色（明確列出每位角色對應第幾格，嚴禁畫成通用陌生角色）。
  - 畫風 100% 鎖定「極細劇場版 2D 平塗作畫」：極細深炭灰鋼筆原畫線稿（#1A1C22）、100% 純平塗硬邊色塊（嚴禁 3D 寫實光影或柔焦油畫感）、極深黑虛空背景（#0A0B0E）、所有能量特效採用 2D 幾何作畫語彙（銳利收尖線條＋尖銳三角形＋細小方塊）。
- **附件 2「rhythm_partX.mp4」＝ 100% 強制鎖定 1:1 節奏、每一秒切點與透視運鏡**：
  請嚴格按照這支 10 秒原片的時間軸與動作切點執行（如有改色規則，在此明確註明，例如「將原片所有紅布／紅光 100% 替換為金黃閃電色 #F5C228 / #FFE878」）：
  - **0.0s–X.Xs**：<精確動作、角色對應附件 1 第幾格、鏡頭景別>
  - **X.Xs–Y.Ys**：<精確轉場、特效幾何語彙與節奏停留>
  - **Y.Ys–10.0s**：<結尾構圖、透視關係與定格細節>
請務必同時把附件 1 的人物外觀／極細平塗畫風與附件 2 的 1:1 每一秒節奏死鎖在一起，生成這支 10 秒 16:9 影片！
```
