const fs = require('fs');
const files = fs.readdirSync('_posts').filter(f => f.endsWith('.md'));
const titles = {};
let dup = 0;
for (const f of files) {
  const c = fs.readFileSync('_posts/' + f, 'utf8');
  const m = c.match(/title:\s*"([^"]+)"/);
  if (m) {
    if (titles[m[1]]) { console.log('DUP:', m[1], f, '<->', titles[m[1]]); dup++; }
    titles[m[1]] = f;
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
  // 本文（front matter 以外）への生リンク混入は従来どおり拒否
  if (/amazon\.co\.jp|hb\.afl\.rakuten|bit\.ly/.test(body)) { console.log('LINK LEAK:', f); bad++; }
  // affiliate 項目の整合性・記録照合
  if (/^affiliate:/m.test(fm)) {
    const link = (fm.match(/affiliate_link:\s*"([^"]+)"/) || [])[1];
    const adv = (fm.match(/affiliate_advertiser:\s*"([^"]+)"/) || [])[1];
    if (!/affiliate:\s*true/.test(fm) || !link || !adv) {
      console.log('AFFILIATE INCOMPLETE:', f); bad++;
    } else if (!ADS.includes(link.split('&tag=')[0]) && !ADS.includes(link)) {
      console.log('AFFILIATE URL NOT RECORDED:', f, link); bad++;
    }
  }
}
// レイアウト側の開示とリンク属性チェック
const layout = fs.readFileSync('_layouts/post.html', 'utf8');
if (/affiliate_link/.test(layout)) {
  if (!/アフィリエイト広告を含みます/.test(layout)) { console.log('LAYOUT: disclosure missing'); bad++; }
  if (!/rel="sponsored nofollow noopener"/.test(layout)) { console.log('LAYOUT: rel attribute missing'); bad++; }
  if (!/広告 \(PR\)/.test(layout)) { console.log('LAYOUT: ad label missing'); bad++; }
}
console.log('bad:', bad);
