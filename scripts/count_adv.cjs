const fs=require('fs');const d='_posts';const f=fs.readdirSync(d).filter(x=>x.endsWith('.md'));
let adv={};for(const x of f){const c=fs.readFileSync(d+'/'+x,'utf8');const m=c.match(/affiliate_advertiser:\s*"([^"]+)"/);if(m)adv[m[1]]=(adv[m[1]]||0)+1;}
console.log(JSON.stringify(adv,null,2));console.log('total',f.length);
