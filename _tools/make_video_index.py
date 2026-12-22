# -*- coding: utf-8 -*-
"""videos/manifest.csv から動画一覧ギャラリー videos/index.html を作る。"""
import csv
import html
import os

ROOT = r"C:\Users\chi\Downloads\oshi-katsu-guide"
VIDEOS = os.path.join(ROOT, "videos")
MANIFEST = os.path.join(VIDEOS, "manifest.csv")
OUT = os.path.join(VIDEOS, "index.html")

THEME_LABEL = {"techo": "手帳クリーム", "night": "ペンライトナイト", "mint": "ミント",
               "lavender": "ラベンダー", "paper": "新聞紙", "sakura": "さくら"}

with open(MANIFEST, encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

cards = []
for r in rows:
    stem = os.path.splitext(r["video"])[0]
    thumb = f"thumbs/{stem}.png"
    theme = THEME_LABEL.get(r["theme"], r["theme"])
    secs = float(r["seconds"])
    dur = f"{int(secs // 60)}:{int(secs % 60):02d}" if secs >= 60 else f"{secs:.0f}秒"
    cards.append(f"""
    <article class="card" data-title="{html.escape(r['title']).lower()}">
      <div class="tape"></div>
      <div class="num">No.{int(r['no']):02d}</div>
      <video controls preload="none" poster="{thumb}" src="{r['video']}"></video>
      <h3>{html.escape(r['title'])}</h3>
      <p class="meta"><span class="badge">{html.escape(theme)}</span> {dur}</p>
    </article>""")

page = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>推し活手帳 ショート動画一覧（{len(rows)}本）</title>
<style>
  :root {{ --paper:#fdf6e9; --line:#e8dcc4; --ink:#4a3f33; --soft:#7a6c58;
          --pink:#f2b8c6; --mint:#bfe3d0; --lav:#d8cdf0; --yel:#f5e3a8; --card:#fffdf7; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--paper);
         background-image:repeating-linear-gradient(transparent, transparent 31px, var(--line) 32px);
         color:var(--ink); font-family:"Yu Gothic","Meiryo",sans-serif; }}
  header {{ padding:28px 24px 8px; }}
  h1 {{ margin:0; font-size:1.7rem; display:inline-block;
       background:linear-gradient(transparent 60%, var(--pink) 60%); }}
  .sub {{ color:var(--soft); margin:8px 0 0; }}
  .toolbar {{ padding: 12px 24px; display:flex; gap:12px; align-items:center; flex-wrap:wrap; }}
  input[type=search] {{ padding:8px 14px; border:1.5px dashed var(--soft); border-radius:999px;
                        background:var(--card); font-size:.95rem; width:min(320px,100%); }}
  .count {{ color:var(--soft); font-size:.9rem; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(210px, 1fr));
           gap:22px; padding:12px 24px 64px; }}
  .card {{ background:var(--card); border:1px solid var(--line); padding:12px 12px 10px;
          position:relative; box-shadow:2px 3px 8px rgba(74,63,51,.12); }}
  .card:nth-child(odd) {{ transform:rotate(-.4deg); }}
  .card:nth-child(even) {{ transform:rotate(.4deg); }}
  .tape {{ position:absolute; top:-9px; left:50%; width:64px; height:18px;
          transform:translateX(-50%) rotate(-3deg); background:var(--pink); opacity:.85; }}
  .card:nth-child(even) .tape {{ background:var(--lav); }}
  .num {{ position:absolute; top:20px; left:20px; z-index:2; background:var(--yel);
         border-radius:3px; padding:1px 8px; font-size:.75rem; font-weight:700; }}
  video {{ width:100%; display:block; background:#000; border-radius:2px; }}
  h3 {{ font-size:.92rem; margin:8px 0 4px; line-height:1.5; }}
  .meta {{ margin:0; font-size:.78rem; color:var(--soft); }}
  .badge {{ display:inline-block; background:var(--mint); border-radius:999px;
           padding:0 10px; margin-right:4px; font-size:.72rem; color:var(--ink); }}
</style>
</head>
<body>
<header>
  <h1>推し活手帳 ショート動画一覧</h1>
  <p class="sub">全 {len(rows)} 本 ・ 縦型（9:16） ・ サムネイルをタップすると再生できます</p>
</header>
<div class="toolbar">
  <input id="q" type="search" placeholder="タイトルで絞り込み…">
  <span class="count" id="count">{len(rows)} 本</span>
</div>
<main class="grid" id="grid">
{''.join(cards)}
</main>
<script>
  const q = document.getElementById('q');
  const cards = [...document.querySelectorAll('.card')];
  const count = document.getElementById('count');
  q.addEventListener('input', () => {{
    const v = q.value.trim().toLowerCase();
    let n = 0;
    cards.forEach(c => {{
      const show = !v || c.dataset.title.includes(v);
      c.style.display = show ? '' : 'none';
      if (show) n++;
    }});
    count.textContent = n + ' 本';
  }});
</script>
</body>
</html>"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(page)
print("wrote", OUT)
