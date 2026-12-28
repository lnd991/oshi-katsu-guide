const fs = require('fs');
const files = fs.readdirSync('_posts').filter(f => f.endsWith('.md'));
const titles = {};
let dup = 0;
for (const f of files) {
  const c = fs.readFileSync('_posts/' + f, 'utf8');
  const m = c.match(/title:\s*"?([^"\n]+)"?/);
  if (m) {
    const t = m[1].trim();
    if (titles[t]) { console.log('DUP:', t, f, '<->', titles[t]); dup++; }
    titles[t] = f;
  }
}
console.log('files:', files.length, 'dups:', dup);
const cats = {};
for (const f of files) {
  const c = fs.readFileSync('_posts/' + f, 'utf8');
  const m = c.match(/category:\s*(\w+)/);
  if (m) cats[m[1]] = (cats[m[1]] || 0) + 1;
}
console.log(JSON.stringify(cats));
const ADS = fs.existsSync('ADS.md') ? fs.readFileSync('ADS.md', 'utf8') : '';
if (!ADS) console.log('WARN: ADS.md not found');
// フロントマター必須項目チェック
let bad = 0;
for (const f of files) {
  const c = fs.readFileSync('_posts/' + f, 'utf8');
  if (!/^---\n/.test(c) || !/title:/.test(c) || !/category:/.test(c) || !/date:/.test(c) || !/description:/.test(c)) {
    console.log('BAD FRONTMATTER:', f); bad++;
  }
  const parts = c.split('---');
  const fm = parts[1] || '';
  const body = parts.slice(2).join('---');
  // 本文（front matter 以外）への生リンク混入は拒否
  if (/amazon\.co\.jp|hb\.afl\.rakuten|bit\.ly|px\.a8\.net/.test(body)) { console.log('LINK LEAK:', f); bad++; }
  // 全記事に広告（1記事1枠）を必須とし、リンク先を検証する
  const link = (fm.match(/affiliate_link:\s*"([^"]+)"/) || [])[1];
  const adv = (fm.match(/affiliate_advertiser:\s*"([^"]+)"/) || [])[1];
  const cta = (fm.match(/affiliate_cta:\s*"([^"]+)"/) || [])[1];
  if (!/affiliate:\s*true/.test(fm) || !link || !adv) {
    console.log('AFFILIATE MISSING/INCOMPLETE:', f); bad++;
  } else if (link.startsWith('https://www.amazon.co.jp/s?k=')) {
    if (!link.endsWith('&tag=oshikatsu-guide-22')) { console.log('AMAZON TAG MISMATCH:', f, link); bad++; }
    if (adv !== 'Amazon') { console.log('AMAZON ADVERTISER MISMATCH:', f); bad++; }
  } else if (link.startsWith('https://px.a8.net/svt/ejp?a8mat=')) {
    if (!ADS.includes(link)) { console.log('A8 URL NOT RECORDED:', f, link); bad++; }
    if (!cta) { console.log('A8 CTA MISSING:', f); bad++; }
  } else if (link.startsWith('https://hb.afl.rakuten.co.jp/hgc/')) {
    if (!ADS.includes(link)) { console.log('RAKUTEN URL NOT RECORDED:', f, link); bad++; }
    if (adv !== '楽天市場') { console.log('RAKUTEN ADVERTISER MISMATCH:', f); bad++; }
  } else if (link.startsWith('https://store.shopping.yahoo.co.jp/')) {
    if (!ADS.includes(link)) { console.log('YAHOO SHOPPING URL NOT RECORDED:', f, link); bad++; }
    if (adv !== 'Yahoo!ショッピング') { console.log('YAHOO SHOPPING ADVERTISER MISMATCH:', f); bad++; }
  } else {
    console.log('ROGUE AFFILIATE LINK:', f, link); bad++;
  }
}
// レイアウト側の開示・2接点・リンク属性チェック
const layout = fs.readFileSync('_layouts/post.html', 'utf8');
if (/affiliate_link/.test(layout)) {
  if (!/アフィリエイト広告を含みます/.test(layout)) { console.log('LAYOUT: disclosure missing'); bad++; }
  if (!/rel="sponsored nofollow noopener"/.test(layout)) { console.log('LAYOUT: rel attribute missing'); bad++; }
  if (!/広告 \(PR\)/.test(layout)) { console.log('LAYOUT: ad label missing'); bad++; }
  if (!/cta-strip/.test(layout)) { console.log('LAYOUT: top strip missing'); bad++; }
  if (!/data-ad-position="top"/.test(layout)) { console.log('LAYOUT: ad_position top missing'); bad++; }
  if (!/data-ad-position="bottom"/.test(layout)) { console.log('LAYOUT: ad_position bottom missing'); bad++; }
}
// GA4 affiliate_click イベントの実装チェック
const def = fs.readFileSync('_layouts/default.html', 'utf8');
if (!/affiliate_click/.test(def) || !/data-ad-name/.test(def)) { console.log('GA: affiliate_click tracking missing'); bad++; }
console.log('bad:', bad);
