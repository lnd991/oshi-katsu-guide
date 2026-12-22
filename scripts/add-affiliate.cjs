const fs = require('fs');

const TAG = 'loopbg-22';
const postsDir = '_posts';

// カテゴリごとの Amazon 検索キーワード（記事テーマに合わせる）
const CATEGORY_KEYWORDS = {
  ticket: '推し活 チケットケース',
  live: 'ライブ 持ち物 グッズ',
  goods: '推し活 グッズ 収納',
  record: '推し活 記録 ノート',
  budget: '家計簿 アプリ',
};

// スラッグ単位の個別キーワード（カテゴリ既定より記事に合うもの）
const SLUG_KEYWORDS = {
  'badge-acrylic-organize-checklist': '缶バッジ 収納',
  'plush-care-checklist': 'ぬいぐるみ 収納',
  'tapestry-storage-checklist': 'タペストリー 収納',
  'goods-display-checklist': 'フィギュア ディスプレイ',
  'goods-storage-checklist': '収納ボックス',
  'goods-transport-checklist': 'キャリーケース',
  'record-backup-checklist': '外付けHDD',
  'photo-organizing-checklist': '写真 整理 アルバム',
  'first-live-packing-checklist': 'ライブ 持ち物',
  'rainy-day-venue-checklist': 'レインコート',
  'summer-venue-checklist': '冷却グッズ',
  'venue-access-checklist': 'モバイルバッテリー',
  'ticket-counter-pickup-checklist': '電子チケット',
  'ticket-resale-scam-checklist': 'チケット 転売',
  'budget-planning-checklist': '家計簿 アプリ',
  'trip-saving-checklist': '貯金箱',
};

const files = fs.readdirSync(postsDir).filter(f => f.endsWith('.md')).sort();
let added = 0, skipped = 0;

for (const f of files) {
  const p = postsDir + '/' + f;
  let c = fs.readFileSync(p, 'utf8');
  if (/^affiliate:/m.test(c)) { skipped++; continue; }

  const catM = c.match(/category:\s*(\w+)/);
  const category = catM ? catM[1] : '';
  const slug = f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
  const keyword = SLUG_KEYWORDS[slug] || CATEGORY_KEYWORDS[category] || '推し活';
  const url = 'https://www.amazon.co.jp/s?k=' + encodeURIComponent(keyword) + '&tag=' + TAG;

  const lines = c.split('\n');
  // front matter の閉じ '---'（2個目）を探す
  let close = -1, count = 0;
  for (let i = 0; i < lines.length; i++) {
    if (lines[i].trim() === '---') { count++; if (count === 2) { close = i; break; } }
  }
  if (close < 0) { console.log('NO FRONTMATTER:', f); continue; }

  const insert = [
    'affiliate: true',
    'affiliate_link: "' + url + '"',
    'affiliate_advertiser: "Amazon"',
  ];
  lines.splice(close, 0, ...insert);
  fs.writeFileSync(p, lines.join('\n'));
  added++;
}

console.log('added:', added, 'skipped:', skipped);
