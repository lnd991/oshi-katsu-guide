const fs = require('fs');

const TAG = 'oshikatsu-guide-22';
const dir = '_posts';

const CATEGORY_KEYWORDS = {
  ticket: 'チケットケース',
  live: 'ライブ 持ち物',
  goods: '推し活 グッズ 収納',
  record: 'ノート',
  budget: '家計簿',
};

// 記事単位の Amazon 検索キーワード（スラッグ -> キーワード）
const SLUG_KEYWORDS = {
  // ticket
  'ticket-ordering-checklist': 'チケットケース',
  'yearly-ticket-schedule-checklist': 'スケジュール帳',
  'winner-email-safety-checklist': 'フィッシング対策',
  'ticket-counter-pickup-checklist': 'チケットホルダー',
  'ticket-cancellation-checklist': 'チケットケース',
  'show-postponement-checklist': 'チケットケース',
  'seat-visibility-checklist': 'ライブ 双眼鏡',
  'seat-type-selection-checklist': 'ライブ チケット',
  'payment-and-entry-checklist': 'スマホケース',
  'pair-seating-checklist': 'チケットケース',
  'official-account-registration-checklist': 'パスワード管理',
  'lottery-fallback-checklist': 'ライブ チケット',
  'group-ordering-checklist': '旅行 ポーチ',
  'fanclub-joining-checklist': '手帳',
  'entry-notification-checklist': 'クリアファイル',
  'ticket-companion-schedule': 'カレンダー 手帳',
  'ticket-electronic-vs-paper': 'チケットホルダー',
  'ticket-resale-trade': 'チケットケース',
  'ticket-waiting-period': 'スケジュール帳',
  'ticket-faq': 'チケットケース',
  'ticket-reception-types-explained': 'チケットケース',
  // live
  'after-show-departure-checklist': '防犯ブザー',
  'benefit-event-checklist': 'ライブ 持ち物',
  'first-live-packing-checklist': 'ライブ 持ち物',
  'health-preparation-checklist': 'サプリメント',
  'rainy-day-venue-checklist': 'レインコート',
  'safe-return-checklist': '防犯ブザー',
  'show-day-timing-checklist': '腕時計',
  'streaming-viewing-checklist': 'タブレットスタンド',
  'summer-venue-checklist': '冷却グッズ',
  'trip-planning-checklist': 'キャリーケース',
  'venue-access-checklist': 'モバイルバッテリー',
  'venue-etiquette-checklist': 'ライブ 持ち物',
  'venue-meal-break-checklist': 'ウエストポーチ',
  'venue-rules-checklist': 'ライブ 持ち物',
  'waiting-time-checklist': '折りたたみ椅子',
  'live-day-flow': 'ライブ 持ち物',
  'live-expedition-packing': '圧縮袋',
  'live-goods-line-qna': '折りたたみ椅子',
  'live-manner-rules': 'ライブ 持ち物',
  'first-venue-day-flow': 'ライブ 持ち物',
  'venue-types-and-seating-explained': '双眼鏡',
  // goods
  'plush-care-checklist': 'ぬいぐるみ 収納',
  'tapestry-storage-checklist': 'タペストリー 収納',
  'limited-vs-regular-goods-checklist': 'コレクションケース',
  'goods-transport-checklist': 'キャリーケース',
  'goods-storage-checklist': '収納ボックス',
  'goods-shipping-checklist': '梱包材',
  'goods-preorder-checklist': 'カレンダー',
  'goods-pouch-checklist': 'ポーチ',
  'goods-inventory-checklist': 'ラベルライター',
  'goods-display-checklist': 'フィギュア ディスプレイ',
  'goods-delivery-inspection-checklist': '梱包材',
  'goods-catalog-checklist': 'アルバム',
  'goods-declutter': '収納ボックス',
  'goods-display-vs-storage': 'コレクションケース',
  'goods-official-vs-unofficial': 'コレクションケース',
  'goods-storage-environment': '防湿庫',
  'enjoy-goods-long-term': 'コレクションケース',
  'goods-storage-types-compared': '収納ボックス',
  // record
  'application-history-checklist': 'クリアファイル',
  'attendance-history-table-checklist': 'ノート',
  'attendance-record-checklist': 'ノート',
  'fan-calendar-checklist': 'カレンダー',
  'fan-goals-checklist': '手帳',
  'monthly-review-checklist': '手帳',
  'photo-organizing-checklist': '写真 整理 アルバム',
  'record-backup-checklist': '外付けHDD',
  'record-note-template-checklist': 'ノート',
  'sns-posting-rules-checklist': 'スマホスタンド',
  'trip-log-checklist': 'ノート',
  'year-end-review-checklist': '手帳',
  'record-portfolio': 'ファイル',
  'record-reuse': 'ノート',
  'record-sns-separation': 'スマホスタンド',
  'before-starting-oshikatsu': '手帳',
  'oshi-katsu-glossary': '辞典',
  'seasonal-rhythm-of-fan-activity': 'カレンダー',
  'why-keep-attendance-records': 'ノート',
  // budget
  'budget-planning-checklist': '家計簿',
  'big-purchase-cooldown-checklist': '貯金箱',
  'declutter-goods-checklist': '収納ボックス',
  'fanclub-renewal-checklist': 'カレンダー',
  'household-memo-checklist': '家計簿',
  'impulse-control-checklist': '貯金箱',
  'life-balance-checklist': '家計簿 アプリ',
  'monthly-expense-adjust-checklist': '家計簿',
  'payment-methods-checklist': 'カードケース',
  'points-campaign-checklist': 'ポイントカードケース',
  'ticket-resale-scam-checklist': 'チケットケース',
  'transport-hotel-compare-checklist': '旅行 かばん',
  'trip-saving-checklist': '貯金箱',
  'budget-continue-pause': '手帳',
  'budget-family-friends': '家計簿',
  'budget-one-week-rule': '貯金箱',
  'trip-cost-breakdown-explained': 'スーツケース',
  'why-fan-budget-matters': '家計簿',
};

// A8 提携中プログラム（テキスト素材・通常広告用）の配置先
// しまうまプラス承認後は badge-acrylic を差し替え候補として ADS.md に記録
const A8_OVERRIDES = {
  'goods-buying-checklist': {
    link: 'https://px.a8.net/svt/ejp?a8mat=4BIWSN+84BVKQ+4RNG+BWVTE',
    advertiser: 'サプライズボックス',
    cta: '推しグッズ定期便【サプライズボックス】を見る →',
  },
  'badge-acrylic-organize-checklist': {
    link: 'https://px.a8.net/svt/ejp?a8mat=4BIWSN+8CNY1M+2ZQM+TRVYQ',
    advertiser: 'Cherish Palette',
    cta: '推し色カスタムグッズ【Cherish Palette】を見る →',
  },
  'goods-online-ordering-checklist': {
    link: 'https://px.a8.net/svt/ejp?a8mat=4BIWSN+84XB6I+5KE6+5YJRM',
    advertiser: 'オリジナルファクトリー',
    cta: 'グッズ制作【オリジナルファクトリー】を見る →',
  },
};

const files = fs.readdirSync(dir).filter(f => f.endsWith('.md')).sort();
let added = 0, updated = 0, a8 = 0, unmapped = [];
const uniqueLinks = new Set();

for (const f of files) {
  const p = dir + '/' + f;
  let c = fs.readFileSync(p, 'utf8');
  const slug = f.replace(/^\d{4}-\d{2}-\d{2}-/, '').replace(/\.md$/, '');
  const cat = (c.match(/category:\s*(\w+)/) || [])[1] || '';

  let link, advertiser = 'Amazon', cta = null;
  if (A8_OVERRIDES[slug]) {
    link = A8_OVERRIDES[slug].link;
    advertiser = A8_OVERRIDES[slug].advertiser;
    cta = A8_OVERRIDES[slug].cta;
    a8++;
  } else {
    const kw = SLUG_KEYWORDS[slug] || CATEGORY_KEYWORDS[cat] || '推し活';
    if (!SLUG_KEYWORDS[slug]) unmapped.push(slug);
    link = 'https://www.amazon.co.jp/s?k=' + encodeURIComponent(kw) + '&tag=' + TAG;
  }
  uniqueLinks.add(link);

  const hasAff = /^affiliate:/m.test(c);
  if (!hasAff) {
    const lines = c.split('\n');
    let close = -1, count = 0;
    for (let i = 0; i < lines.length; i++) {
      if (lines[i].trim() === '---') { count++; if (count === 2) { close = i; break; } }
    }
    if (close < 0) { console.log('NO FRONTMATTER:', f); continue; }
    const insert = [
      'affiliate: true',
      'affiliate_link: "' + link + '"',
      'affiliate_advertiser: "' + advertiser + '"',
    ];
    if (cta) insert.push('affiliate_cta: "' + cta + '"');
    lines.splice(close, 0, ...insert);
    fs.writeFileSync(p, lines.join('\n'));
    added++;
  } else {
    let out = c;
    out = out.replace(/affiliate_link:\s*"[^"]*"/, 'affiliate_link: "' + link + '"');
    out = out.replace(/affiliate_advertiser:\s*"[^"]*"/, 'affiliate_advertiser: "' + advertiser + '"');
    out = out.replace(/^affiliate_cta:.*\n?/m, '');
    if (cta) {
      out = out.replace(/^(affiliate_advertiser:\s*"[^"]*")/m, '$1\naffiliate_cta: "' + cta + '"');
    }
    if (out !== c) { fs.writeFileSync(p, out); updated++; }
  }
}

console.log('added:', added, 'updated:', updated, 'a8 placements:', a8);
console.log('unique links:', uniqueLinks.size);
if (unmapped.length) console.log('unmapped slugs (category default used):', unmapped.join(', '));
