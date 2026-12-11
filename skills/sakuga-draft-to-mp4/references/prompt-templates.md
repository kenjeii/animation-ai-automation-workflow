# Prompt Templates for 2×2 Same-Canvas Cel Clean-Up

## 1. Sonny Boy × Ping Pong Flat-Cel Style (Batch 1 Calibration)

Use for the **first** 2×2 grid (`1920×1080`, 4 consecutive frames of a core action cut). Customize the character, palette hex codes, and 4 panel action descriptions to match the draft:

```text
請將這張 2x2 四宮格動畫草稿，嚴格保持原本的 2x2 四宮格排版（16:9 橫向、保留細黑十字分隔線、不要任何文字或編號），重繪成日本風格化 2D 動畫《漂流少年 Sonny Boy》結合《乒乓 Ping Pong the Animation》的美術風格：

1. 勾線與上色原則（極重要）：
   - 人物與物體使用乾淨、俐落、富有手繪表現力的黑色墨線勾邊（Clean crisp black ink outlines）。
   - 全畫面採用「純平面色塊（100% Flat solid color fills）」，嚴禁過度陰影、嚴禁柔邊噴槍漸層、嚴禁 AI 感發光濾鏡、嚴禁寫實光影或寫實煙霧。

2. 極簡抽象兩色背景（四格背景必須完全一致）：
   - 天空：單一純色淺冷灰藍（#DCE4EC），不要畫雲朵或複雜天空。
   - 底部 25% 遠景城市／高架橋剪影：單一純色灰靛藍（#2E3B4E），僅用極簡乾淨的直線幾何輪廓勾勒出抽象城市與橋面，不畫窗戶細節、不畫瓦礫、不畫火焰。

3. 人物設計與嚴格姿態鎖定：
   - 每一格中主角（<填寫角色簡潔平塗外觀與色票>）的畫面位置、大小比例與動作姿態，必須 100% 嚴格對應原草稿該格的動作：
     * 左上：<描述第 1 格姿態與特效>
     * 右上：<描述第 2 格姿態與特效>
     * 左下：<描述第 3 格姿態與特效>
     * 右下：<描述第 4 格姿態與特效>
   - 所有能量／斬擊特效都用「銳利純平色塊＋俐落黑邊」表現（紅 #E62E2D、金 #FFC72C、紫 #9B30FF），不要柔光暈染。
```

## 2. Continuation Batch Prompt (Same Chat Thread)

Send in the **exact same Gemini conversation** right after Batch 1 so Gemini preserves 100% visual continuity:

```text
請完全延續上一張圖的《Sonny Boy × 乒乓》風格、完全相同的角色造型、線條粗細、100% 純平面無陰影上色與極簡兩色背景（天空 #DCE4EC、底部城市高架橋剪影 #2E3B4E），嚴格維持 2x2 四宮格（16:9、細黑十字分隔、無文字），重繪這 4 格：
- 左上：<描述第 1 格>
- 右上：<描述第 2 格>
- 左下：<描述第 3 格>
- 右下：<描述第 4 格>
```

## 3. Overlapping Sliding-Window Anchor Batch (Ultra-Low Cross-Batch Flicker)

When placing the **already-finished last frame of Batch N** in the top-left slot alongside 3 new draft frames:

```text
左上角已經是定稿完成的參考原畫，請「原封不動完全保留左上角的畫風、線寬、配色、角色造型與背景」，嚴格維持 2x2 四宮格排版（16:9、無文字），用完全一致的筆觸與 100% 純平面無陰影上色，補完右上、左下、右下這 3 格草稿：
- 左上：保持原樣（鎖定參考格）。
- 右上：<描述第 2 格>
- 左下：<描述第 3 格>
- 右下：<描述第 4 格>
```

## 4. Pure Character Cel Separation Mode (Chroma Key / Flat Void BG)

Use when separating Foreground Character Motion from a static or 3D-rendered Background Plate:

```text
請嚴格維持 2x2 四宮格排版（16:9、無文字），只重繪四格草稿中的「人物與武器」，背景全部填充為 100% 均勻單一純色（#00FF00 綠幕 或 #E5E8EC 均勻純灰底，完全不要畫任何建築、地平線、陰影或特效光暈）。人物採用《Sonny Boy × 乒乓》乾淨黑色墨線＋純平面色塊上色，每一格的角色位置、大小與姿態 100% 對齊原草稿。
```
