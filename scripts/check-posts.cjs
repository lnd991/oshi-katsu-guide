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
// フロントマター必須項目チェック
let bad = 0;
for (const f of files) {
  const c = fs.readFileSync('_posts/' + f, 'utf8');
  if (!/^---\n/.test(c) || !/title:/.test(c) || !/category:/.test(c) || !/date:/.test(c) || !/description:/.test(c)) {
    console.log('BAD FRONTMATTER:', f); bad++;
  }
  if (/amazon\.co\.jp|hb\.afl\.rakuten|bit\.ly|affiliate/.test(c)) { console.log('LINK LEAK:', f); bad++; }
}
console.log('bad:', bad);
