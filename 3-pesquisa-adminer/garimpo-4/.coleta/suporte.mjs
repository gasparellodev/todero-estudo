export default async function setup(agent) {
const fs = await import('node:fs/promises');
const path = await import('node:path');
const crypto = await import('node:crypto');
const root = '/Users/gasparellodev/Documents/ChatGPT/minerador/garimpo-4';
const dir = path.join(root,'.coleta');
const slug = v => String(v??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const codec = 'https://app.adminer.pro/users/me/products';
let browser;
const tabs = new Map();
let catalog = {};
try { catalog = JSON.parse(await fs.readFile(path.join(dir,'buscas.json'),'utf8')); } catch {}
const connect = async id=> {
 browser = await agent.browsers.get(id);
 await browser.nameSession('🔎 Garimpo por cantos da casa');
};
const get = async tag=>{
 if (!tabs.has(tag)) {
   tabs.set(tag, browser.tabs.new());
 }
 return tabs.get(tag);
};
const open = async (t,u) => {
 if (await t.url()!==u) await t.goto(u);
};
const scan = async (term,order='growth', low=4, limit=50,index=0) => {
 const t=await get('query'+index);
 const u=new URL(codec+'/');
 for(const [k,v] of Object.entries({by_order:order,by_price:'18750,375000',by_ads_count:low+',65',by_currency:'COP',by_title:term}))if(v)u.searchParams.set(k,v);
 await open(t,u.href);
 await t.playwright.locator('#renderProducts .ad-card').first().waitFor({timeoutMs:4000}).catch(()=>{});
 const rows=await t.playwright.evaluate(()=>[...document.querySelectorAll('#renderProducts .ad-card')].map(e=>{
  const a=e.querySelector('a.product-btn');
  const l=e.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
  const pick=s=>l[l.indexOf(s)+1];
  return {name:a?.innerText,url:a?.href,ads:+pick('Anúncios Rodando'),seven:pick('Escala 7 dias'),date:pick('Publicado em'),price:Number(pick('Vendido por')?.replace(/[^0-9]/g,''))};
 }).filter(x=>x.url));
 catalog[[term,order,low].join('|')]=rows;
 return [term,rows.length,rows.filter(x=>x.price>=59900&&x.price<=149900).slice(0,limit).map(x=>[x.url.split('/').at(-1),x.name,x.price,x.ads,x.seven].join(' | '))];
};
const saveCatalog=()=>fs.writeFile(path.join(dir,'buscas.json'),JSON.stringify(catalog,null,2));
const readProduct=async(t,u)=>{
 await open(t,u);
 await t.playwright.locator('#renderAds .ad-card').first().waitFor({timeoutMs:4500}).catch(()=>{});
 return t.playwright.evaluate(()=>{
  const l=document.body.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
  const j=l.indexOf('Detalhes do Produto');
  const h=l.slice(j,j+38);
  const pick=s=>h.includes(s)?h[h.indexOf(s)+1]:'';
  const sales=[...document.querySelectorAll('a')].find(a=>a.innerText.trim()==='Página de Vendas')?.href;
  const photoSrc=[...document.querySelectorAll('img#adImage')].find(x=>!x.closest('#renderAds'))?.getAttribute('src');
  const cards=[...document.querySelectorAll('#renderAds .ad-card')].map(e=>{
   const l=e.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
   const pick=s=>l.includes(s)?l[l.indexOf(s)+1]:'';
   const a=e.querySelector('a[href*="ads_premium"]');
   const m=e.querySelector('video')??e.querySelector('img.adp-image-intro');
   const key=m?.querySelector('source')?.getAttribute('src')??m?.getAttribute('data-src')??m?.getAttribute('src');
   return {url:a?.href,advertiser:a?.innerText.trim(),time:pick('publicado'),days:Number(pick('ativo')?.match(/\d+/)?.[0])||null,reuse:Number(l.find(s=>/anúncio/.test(s))?.match(/\d+/)?.[0])||null,key:key?.split('?')[0],kind:m?.tagName,title:l.at(-4)};
  }).filter(x=>x.url);
  const chart=[...document.querySelectorAll('.apexcharts-xaxis-texts-g text')].map(x=>x.textContent.trim());
  return {title:j>=0?h[1]:'',seven:pick('Escala 7 Dias'),published:pick('Publicado em'),price:pick('Vendido Por'),ads:pick('Anúncios Rodando'),creatives:pick('Criativos Rodando'),peak:pick('Pico de Escala'),chart,sales,photoSrc,cards};
 });
};
const readAd=async(t,a)=>{
 await open(t,a.url);
 const card=t.playwright.locator('.card-body.ad-card').first();
 await card.waitFor({timeoutMs:5500});
 const more=card.locator('#see-more-post-copy');
 if(await more.isVisible())await more.click({timeoutMs:1500}).catch(()=>{});
 const obs=await card.evaluate(e=>{
   const l=e.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
   const pick=s=>l.includes(s)?l[l.indexOf(s)+1]:'';
   const links=[...e.querySelectorAll('a')];
   const x=e.querySelector('#ad-post-copy');
   const media=e.querySelector('video')??e.querySelector('img.ad-card-image');
   return {copy:x?.innerText.trim()??'',truncated:/Ver mais|See more/i.test(x?.innerText??''),title:l.slice(l.lastIndexOf('Página Venda')+1,-1).filter(s=>!['Biblioteca','Página Venda'].includes(s)).join(' · '),cta:l.at(-1),meta:links.find(a=>a.innerText.trim()==='Biblioteca')?.href,sales:links.find(a=>a.innerText.trim()==='Página Venda')?.href,days:Number(pick('Ativo')?.match(/\d+/)?.[0])||null,reuse:Number(l.find(s=>/anúncio/.test(s))?.match(/\d+/)?.[0])||null,published:pick('Publicado'),kind:media?.tagName};
 });
 if(!obs.kind)return {...a,...obs,failure:'Cartão sem elemento de mídia'};
 try{
   const el=card.locator(obs.kind==='VIDEO'?'video':'img.ad-card-image').first();
   const saved=await el.downloadMedia({timeoutMs:7600});
   const b=await fs.readFile(saved);
   return {...a,...obs,saved,sha:crypto.createHash('sha256').update(b).digest('hex'),bytes:b.byteLength};
 }catch (e){return {...a,...obs,failure:'Download não concluído pela interface'};}
};
const loadPage=async(t,u,folder)=>{
 if(!u||!/^https?:\/\//.test(u)||/admin\.shopify|droplatam|dropilatam/i.test(u))return {url:u,issue:'Sem vitrine pública válida'};
 try{
  await open(t,u);
  await t.playwright.locator('h1,main').first().waitFor({timeoutMs:4200}).catch(()=>{});
  const s=await t.playwright.evaluate(()=>{
   const m=document.querySelector('main,[role="main"],#MainContent')??document.body;
   const l=m.innerText.split('\n').map(x=>x.trim()).filter(Boolean).filter(x=>!/\S+@\S+|compró hace|ha comprado hace/i.test(x));
   const hs=[...m.querySelectorAll('h1,h2,h3,h4')].map(x=>x.innerText.trim()).filter(Boolean);
   const faq=[...m.querySelectorAll('summary')].map(x=>x.innerText.trim()).filter(x=>x.includes('?')||/pregunta|garant[ií]a|envío/i.test(x));
   const tags=[...document.querySelectorAll('[id*="releasit"],[id*="easysell"],[class*="_rsi-buy-now"],[class*="es-popup"],[class*="fcod"]')].slice(0,5).map(a=>[a.id,Array.from(a.classList).join(' '),a.innerText.trim().slice(0,70)]);
   const h=document.documentElement.scrollHeight;
   const w=document.documentElement.clientWidth;
   return {title:document.querySelector('h1')?.innerText.trim()??document.title,heads:hs.slice(0,45),text:[...new Set(l)].join('\n').slice(0,18000),faq,tags,h,w};
  });
  s.url=await t.url();
  const host=new URL(s.url).hostname.replace(/^www\./,'').split('.')[0];
  s.rawPrint='pagina-'+slug(host)+'.jpg';
  if(s.h<=14000){
    await fs.writeFile(path.join(folder,s.rawPrint),await t.screenshot({fullPage:true}));
  } else {
    await fs.writeFile(path.join(folder,s.rawPrint),await t.screenshot({clip:{x:0,y:0,width:s.w,height:5000}}));
    s.partialPrint=true;
  }
  return s;
 }catch(e){return {url:u,issue:String(e).split('\n')[0]};}
};
const photo=async (t, folder, src)=>{
 if(!src)return '';
 try{
  const el=t.playwright.locator('img#adImage').first();
  const tmp=await el.downloadMedia({timeoutMs:5500});
  const name='foto-produto'+path.extname(tmp);
  await fs.copyFile(tmp,path.join(folder,name));
  return name;
 }catch{return '';}
};
const quickMd = d => {
 const f=d.folder;
 const img=d.s?.rawPrint?.replace(/\.jpg$/,'.png');
 const price=d.s?.text?.split('\n').filter(x=>/\$\s*\d|\bCOP\b/i.test(x)).slice(0,16)??[];
 const parts=[
 '# '+(d.title||d.n),
 '**Problema → solução (es-CO).** '+d.es,
 '## Adminer',
 `[Ficha na Adminer](${d.url}) · ${d.ads} anúncios ativos · ${d.creatives} criativos ativos · 7 dias: ${d.seven} · Publicado em: ${d.published} · preço: ${d.price}. A variação de 30 dias ficou em aberto.`,
 '**Anunciantes na amostra.** '+d.names.length+' · '+d.names.join(', ')+'.',
 d.photo?`[Foto do produto](${path.join(f,d.photo)})`:'Foto do SKU indisponível na ficha.',
 '## Página de venda',
 d.s?.url?`[Vitrine](${d.s.url}) · ${d.s.title||''}`:'Vitrine indisponível.',
 img?`[Captura](${path.join(f,img)})`:d.s?.issue,
 '**Preços de vitrine.** '+(price.join(' · ')||'Ver a captura da página.'),
 '## Criativos'];
 for(const a of d.final)parts.push(`### ${a.file}`,`[Arquivo](${path.join(f,a.file)}) · [Cartão](${a.url}) · ${a.reuse??'?'} anúncios usando a peça · ${a.days??'?'} dias · **Título:** ${a.title||'indisponível'} · **CTA:** ${a.cta||'indisponível'}.`,a.truncated?'Copy truncada na interface.':'Copy do cartão.',(a.copy||'Campo vazio').split('\n').map(x=>'> '+x).join('\n'));
 parts.push('## Comentários e termos de busca','Comentários públicos não expostos na grade da Adminer. **Perguntas a validar.** '+d.doubts,d.terms.map(x=>'- '+x).join('\n'));
 return parts.filter(Boolean).join('\n\n')+'\n';
};
const collect=async(spec,lane=0)=>{
 const f=path.join(root,spec.c,spec.n);
 const tracking=path.join(dir,spec.id+'.json');
 let old;
 try{
  old=JSON.parse(await fs.readFile(tracking,'utf8'));
  if(old.final.length>=3&&old.s?.rawPrint&&old.photo)return [spec.n,old.final.length,'já salvo',old.title,old.sales];
 }catch{}
 const t=await get(lane+'-product');
 const observation=await readProduct(t,spec.url);
 if(!observation.cards.length)return [spec.n,0,'lista de anúncios vazia',observation.title,observation.sales];
 await fs.mkdir(f,{recursive:true});
 const d={...spec,...observation,folder:f,names:[...new Set(observation.cards.map(x=>x.advertiser).filter(Boolean))],final:old?.final??[],errors:old?.errors??[]};
 const shop=old?.s?.rawPrint?Promise.resolve(old.s):get(lane+'-store').then(w=>loadPage(w,d.sales,f)).then(x=>(d.s=x,x));
 const prodPhoto=old?.photo||photo(t,f,d.photoSrc).then(x=>(d.photo=x,x));
 const seenKeys=new Set();
 const rank=[...d.cards].sort((a,b)=>(b.reuse??0)-(a.reuse??0)||((a.kind==='VIDEO'?0:1)-(b.kind==='VIDEO'?0:1))||((a.days??99)-(b.days??99)));
 const diverse=rank.filter(a=>{
  const k=a.key&& !a.key.startsWith('data:')?a.key:a.url;
  if(seenKeys.has(k))return false;
  seenKeys.add(k);return true;
 });
 const recent=[...rank].sort((a,b)=>(Date.parse(b.time)-Date.parse(a.time))||((a.days??99)-(b.days??99)))[0];
 const targets=[rank[0],recent,...diverse,...rank].filter((a,i,all)=>a&&all.indexOf(a)===i).filter(a=>!d.final.some(x=>x.url===a.url));
 const sha=new Set(d.final.map(a=>a.sha));
 const tryBatch=async(queue)=>{
  const results=await Promise.allSettled(queue.map((a,i)=>get(lane+'-ad'+i).then(t=>readAd(t,a))));
  for(const [i,result] of results.entries()){
   if(result.status==='rejected'){d.errors.push(queue[i].url+' '+String(result.reason).split('\n')[0]);continue;}
   const a=result.value;
   if(!a.sha||sha.has(a.sha)){d.errors.push(a.url+' '+(a.failure??'Mídia duplicada'));continue;}
   const ext=path.extname(a.saved)||(a.kind==='VIDEO'?'.mp4':'.jpg');
   a.file='C0'+(d.final.length+1)+'-'+(slug(a.title).slice(0,48)||'criativo')+ext;
   sha.add(a.sha);
   await fs.copyFile(a.saved,path.join(f,a.file));
   delete a.saved;
   d.final.push(a);
   await fs.writeFile(tracking,JSON.stringify(d,null,2));
   await fs.writeFile(path.join(f,'ficha.md'),quickMd(d));
  }
 };
 let at=0;
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 while(d.final.length<3&&at<Math.min(targets.length,5)){
   const n=3-d.final.length;
   await tryBatch(targets.slice(at,at+n));
   at+=n;
 }
 d.s=await shop;
 d.photo=await prodPhoto;
 if(!d.s?.rawPrint&&d.final[0]?.sales&&d.final[0]?.sales!==d.sales)d.s=await get(lane+'-store').then(w=>loadPage(w,d.final[0].sales,f));
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 await fs.writeFile(path.join(f,'ficha.md'),quickMd(d));
 return [d.n,d.final.length,d.s?.rawPrint??d.s?.issue,d.photo,d.title,d.ads,d.seven,d.errors.length];
};
const load=async file=>JSON.parse(await fs.readFile(path.join(dir,file),'utf8'));
const save=(file,o)=>fs.writeFile(path.join(dir,file),JSON.stringify(o,null,2));

const offerOnly=async (spec,lane=0)=>{
 const f=path.join(root,spec.c,spec.n);
 const tracking=path.join(dir,spec.id+'.json');
 let existing={};
 try{existing=await load(spec.id+'.json');}catch{}
 let observed={};
 try{observed=await load('spec-'+spec.id+'.json');}catch{}
 if(!observed.title&&!existing.title){const t=await get(lane+'-product'); observed=await readProduct(t,spec.url);}
 const d={...spec,...observed,...existing,folder:f};
 d.cards=d.cards??[];d.final=d.final??[];d.errors=d.errors??[];d.names=[...new Set(d.cards.map(a=>a.advertiser).filter(Boolean))];
 if(d.s?.rawPrint)return [d.n,d.final.length,'já salvo',d.s.title,d.cards.length];
 await fs.mkdir(f,{recursive:true});
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 const store=await get(lane+'-store');
 d.s=await loadPage(store,d.sales,f);
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 await fs.writeFile(path.join(f,'ficha.md'),quickMd(d));
 return [d.n,d.final.length,d.s?.rawPrint??d.s?.issue,d.s?.title,d.cards.length];
};
const photoOnly=async (spec)=>{
 const f=path.join(root,spec.c,spec.n);
 const tracking=path.join(dir,spec.id+'.json');
 const d=await load(spec.id+'.json');
 if(d.photo)return d.photo;
 const t=await get('photo-one');
 await open(t,spec.url);
 const cap=await t.capabilities.get('pageAssets');
 const assets=await cap.list();
 const img=await t.playwright.evaluate(()=>[...document.querySelectorAll('img#adImage')].find(e=>!e.closest('#renderAds'))?.getAttribute('src'));
 if(!img)return '';
 const target=assets.assets.find(a=>a.kind==='image'&&a.url.split('?')[0]===img.split('?')[0]);
 if(!target)return '';
 const b=await cap.bundle({inventoryId:assets.id,assetIds:[target.id]});
 if(!b.assets.length)return '';
 const file=b.assets[0].path;
 d.photo='foto-produto'+(path.extname(file)||'.jpg');
 await fs.copyFile(file,path.join(f,d.photo));
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 await fs.writeFile(path.join(f,'ficha.md'),quickMd(d));
 return d.photo;
};

const cardOnly=async(t,a)=>{
 await open(t,a.url);
 const c=t.playwright.locator('.card-body.ad-card').first();
 await c.waitFor({timeoutMs:4400});
 const more=c.locator('#see-more-post-copy');
 if(await more.isVisible())await more.click({timeoutMs:1200}).catch(()=>{});
 const seen=await c.evaluate(e=>{
   const l=e.innerText.split('\n').map(x=>x.trim()).filter(Boolean);
   const pick=s=>l.includes(s)?l[l.indexOf(s)+1]:'';
   const links=[...e.querySelectorAll('a')];
   const cardCopy=e.querySelector('#ad-post-copy');
   const m=e.querySelector('video')??e.querySelector('img.ad-card-image');
   const src=m?.querySelector('source')?.getAttribute('src')??m?.getAttribute('src');
   return {copy:cardCopy?.innerText.trim()??'',truncated:/Ver mais|See more/i.test(cardCopy?.innerText??''),title:l.slice(l.lastIndexOf('Página Venda')+1,-1).filter(x=>!['Biblioteca','Página Venda'].includes(x)).join(' · '),cta:l.at(-1),meta:links.find(x=>x.innerText.trim()==='Biblioteca')?.href,sales:links.find(x=>x.innerText.trim()==='Página Venda')?.href,days:Number(pick('Ativo')?.match(/\d+/)?.[0])||null,reuse:Number(l.find(s=>/anúncio/.test(s))?.match(/\d+/)?.[0])||null,published:pick('Publicado'),kind:m?.tagName,src:src?.split('?')[0]};
 });
 return {...a,...seen};
};
const survey=async(spec,downloadMode='images')=>{
 const tracking=path.join(dir,spec.id+'.json');
 const d=await load(spec.id+'.json');
 const f=d.folder;
 d.final=d.final??[];
 d.capturedAds=d.capturedAds??[];
 const original=d.cards??[];
 const sorted=[...original].sort((a,b)=>(b.reuse??0)-(a.reuse??0)||((a.days??99)-(b.days??99)));
 const fresh=[...original].sort((a,b)=>Date.parse(b.time)-Date.parse(a.time)||((a.days??99)-(b.days??99)))[0];
 const wanted=[sorted[0],fresh,...sorted].filter((x,i,a)=>x&&a.indexOf(x)===i);
 const picked=[...new Map([...d.final,...d.capturedAds].map(x=>[x.url,x])).values()];
 const t=await get('survey-ad');
 for(const a of wanted){
  if(picked.length>=3&&downloadMode!=='fix')break;
  if(picked.length>=5)break;
  if(picked.some(b=>b.url===a.url))continue;
  try{
   const row=await cardOnly(t,a);
   picked.push(row);
   d.capturedAds.push(row);
   await fs.writeFile(tracking,JSON.stringify(d,null,2));
   let saved;
   if(row.kind==='IMG'&&row.src&&downloadMode!=='text'){
    const cap=await t.capabilities.get('pageAssets');
    const inventory=await cap.list();
    const file=inventory.assets.find(x=>x.kind==='image'&&x.url.split('?')[0]===row.src);
    if(file){
     const bundle=await cap.bundle({inventoryId:inventory.id,assetIds:[file.id]});
     saved=bundle.assets[0]?.path;
    }
   } else if(row.kind==='VIDEO'&&downloadMode==='fix'&&d.final.length<3){
    try{saved=await t.playwright.locator('.card-body.ad-card').first().locator('video').first().downloadMedia({timeoutMs:7200});}catch{}
   }
   if(saved&&d.final.length<3){
    const b=await fs.readFile(saved);
    const sha=crypto.createHash('sha256').update(b).digest('hex');
    if(!d.final.some(x=>x.sha===sha)){
      const ext=path.extname(saved);
      const file='C0'+(d.final.length+1)+'-'+(slug(row.title).slice(0,48)||'criativo')+ext;
      await fs.copyFile(saved,path.join(f,file));d.final.push({...row,file,sha,bytes:b.length});
      await fs.writeFile(tracking,JSON.stringify(d,null,2));
    }
   }
  }catch(err){d.errors.push(a.url+' '+String(err).split('\n')[0].slice(0,150));}
 }
 await fs.writeFile(tracking,JSON.stringify(d,null,2));
 return [d.n,d.capturedAds.length,d.final.length,original.length];
};
return {connect,scan,saveCatalog,collect,load,save,get,readProduct,offerOnly,photoOnly,survey};

}
