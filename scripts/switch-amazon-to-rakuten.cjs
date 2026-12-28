const fs=require('fs');const d='_posts';const f=fs.readdirSync(d).filter(x=>x.endsWith('.md')).sort();

// カテゴリ別楽天アフィリエイトリンク（カテゴリ既定）
const RAKUTEN_LINKS={
  ticket:'https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%2581%25E3%2582%25B1%25E3%2583%2583%25E3%2583%2588%25E3%2582%25B1%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9',
  live:'https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%25A2%25E3%2583%2590%25E3%2582%25A4%25E3%2583%25AB%25E3%2583%2590%25E3%2583%2583%25E3%2583%2586%25E3%2583%25AA%25E3%2583%25BC%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9',
  goods:'https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E7%25BC%25B6%25E3%2583%2590%25E3%2583%2583%25E3%2582%25B8%2520%25E5%258F%258E%25E7%25B4%258D%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9',
  record:'https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E6%2589%258B%25E5%25B8%25B3%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9',
  budget:'https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E5%25AE%25B6%25E8%25A8%2588%25E7%25B0%25BF%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9'
};

let changed=0, skipped=0;
for(const x of f){
  const p=d+'/'+x;let c=fs.readFileSync(p,'utf8');
  const slug=x.replace(/^\d{4}-\d{2}-\d{2}-/,'').replace(/\.md$/,'');
  const cat=(c.match(/category:\s*(\w+)/)||[])[1]||'';
  const adv=(c.match(/affiliate_advertiser:\s*"([^"]+)"/)||[])[1]||'';
  if(adv!=='Amazon'){skipped++;continue;}
  // A8配置済み記事は除外（affiliate_ctaがあるか、A8_OVERRIDES相当のスラッグ）
  const a8Slugs=['goods-buying-checklist','badge-acrylic-organize-checklist','goods-online-ordering-checklist'];
  if(a8Slugs.includes(slug)){skipped++;continue;}
  const link=RAKUTEN_LINKS[cat];
  if(!link){skipped++;continue;}
  c=c.replace(/affiliate_link:\s*"[^"]*"/,'affiliate_link: "'+link+'"');
  c=c.replace(/affiliate_advertiser:\s*"[^"]*"/,'affiliate_advertiser: "楽天市場"');
  fs.writeFileSync(p,c);changed++;
}
console.log('changed Amazon->Rakuten:',changed,'skipped (A8/already non-Amazon):',skipped);
