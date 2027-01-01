const fs = require('fs');
const path = require('path');

const goods = [
  'https://store.shopping.yahoo.co.jp/zebrand-shop/2b9onfd4sl.html',
  'https://store.shopping.yahoo.co.jp/busyman-jp/bun515p401211.html',
  'https://store.shopping.yahoo.co.jp/vastmart/131405.html',
  'https://store.shopping.yahoo.co.jp/lool-shop/6qn-badge-tape.html',
];
const live = [
  'https://store.shopping.yahoo.co.jp/ankerdirect/a1257.html',
  'https://store.shopping.yahoo.co.jp/nextfreedom/raincoat.html',
];
const ticket = [
  'https://store.shopping.yahoo.co.jp/zebrand-shop/2bjni3vyu1.html',
  'https://store.shopping.yahoo.co.jp/hatuki/hbk0094329.html',
];
const record = [
  'https://store.shopping.yahoo.co.jp/nolty/6310.html',
  'https://store.shopping.yahoo.co.jp/zebrand-shop/2b9vywuutf.html',
  'https://store.shopping.yahoo.co.jp/goldstone/cardsleeve.html',
];
const budget = [
  'https://store.shopping.yahoo.co.jp/htdd/cp014.html',
  'https://store.shopping.yahoo.co.jp/rimina/r-034.html',
];

const assign = (files, list) => {
  return files.map((f, i) => ({ file: f, link: list[i % list.length] }));
};

const changes = [
  ...assign([
    'goods-catalog-checklist','goods-declutter','goods-delivery-inspection-checklist',
    'goods-display-checklist','goods-display-vs-storage','goods-distribution-changes',
    'goods-inventory-checklist','goods-official-vs-unofficial','goods-pouch-checklist',
    'goods-preorder-checklist','goods-shipping-checklist','goods-storage-environment',
  ], goods),
  ...assign([
    'acrylic-stand-case-compared','after-show-departure-checklist','benefit-event-checklist',
    'first-live-packing-checklist','health-preparation-checklist','live-expedition-packing',
    'live-goods-line-qna','live-manner-rules','rainy-day-venue-checklist',
    'streaming-viewing-checklist','venue-types-and-seating-explained',
  ], live),
  ...assign([
    'entry-notification-checklist','fanclub-joining-checklist','group-ordering-checklist',
    'lottery-fallback-checklist','official-account-registration-checklist','official-resale-growth',
    'pair-seating-checklist','payment-and-entry-checklist','seat-type-selection-checklist',
    'seat-visibility-checklist','show-postponement-checklist','ticket-cancellation-checklist',
    'ticket-companion-schedule',
  ], ticket),
  ...assign([
    'application-history-checklist','attendance-history-table-checklist','attendance-record-checklist',
    'fan-calendar-checklist','fan-goals-checklist','monthly-review-checklist',
    'photo-goods-storage-types','photo-organizing-checklist','record-backup-checklist',
  ], record),
  ...assign([
    'big-purchase-cooldown-checklist','budget-continue-pause','budget-family-friends',
    'budget-one-week-rule','declutter-goods-checklist','expedition-cost-average-pack-guide',
    'fanclub-fee-guide','fanclub-renewal-checklist','household-memo-checklist','impulse-control-checklist',
  ], budget),
];

let count = 0;
const posts = fs.readdirSync('_posts');
for (const { file, link } of changes) {
  const match = posts.find(p => p.endsWith('-' + file + '.md'));
  if (!match) { console.log('NOT FOUND:', file); continue; }
  const p = path.join('_posts', match);
  let c = fs.readFileSync(p, 'utf8');
  const before = c;
  c = c.replace(/affiliate_link:\s*"[^"]*"/, `affiliate_link: "${link}?sc_e=af_ys_aflink"`);
  c = c.replace(/affiliate_advertiser:\s*"[^"]*"/, 'affiliate_advertiser: "Yahoo!ショッピング"');
  if (c !== before) {
    fs.writeFileSync(p, c, 'utf8');
    count++;
  } else {
    console.log('NO CHANGE:', p);
  }
}
console.log('changed:', count, 'of', changes.length);
