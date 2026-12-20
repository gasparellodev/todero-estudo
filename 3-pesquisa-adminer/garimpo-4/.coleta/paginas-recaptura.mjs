export default async function setup(agent, browserId, storefrontId) {
  const fs = await import('node:fs/promises');
  const path = await import('node:path');
  const root = '/Users/gasparellodev/Documents/ChatGPT/minerador/garimpo-4';
  const stage = path.join(root,'.coleta');
  const browser = await agent.browsers.get(browserId);
  await browser.nameSession('📋 Arquitetura das páginas concorrentes');
  const storefront = storefrontId ? await agent.browsers.get(storefrontId) : browser;
  const viewport = await storefront.capabilities.get('viewport');
  const read = async n=>JSON.parse(await fs.readFile(path.join(stage,n),'utf8'));
  const write = async (n,obj)=>fs.writeFile(path.join(stage,n),JSON.stringify(obj,null,2));
  const slug = s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
  const tabs = new Map();
  const tab = async n=>{if(!tabs.has(n))tabs.set(n,(n==='admin'?browser:storefront).tabs.new());return tabs.get(n);};
  const open = async(t,u)=>{if (await t.url()!==u)await t.goto(u);};
  const publicPage = u=> /^https?:\/\//.test(u??'') && !/admin\.shopify|dropilatam|droplatam|app\.dropi/i.test(u);
  const fromAdminer = async (u)=>{
    const t=await tab('admin');
    await open(t,u);
    await t.playwright.locator('a').filter({hasText:'Página de Vendas'}).first().waitFor({timeoutMs:3700}).catch(()=>{});
    return t.playwright.evaluate(()=>{
      const q=document.body?.innerText.split('\n').map(s=>s.trim()).filter(Boolean)??[];
      const i=q.indexOf('Detalhes do Produto');
      const h=q.slice(i,i+33);
      const pick=s=>h.includes(s)?h[h.indexOf(s)+1]:'';
      const sales=[...document.querySelectorAll('a')].find(a=>a.innerText.trim()==='Página de Vendas')?.href;
      const grid=[...document.querySelectorAll('#renderAds .ad-card')].map(e=>{
        const a=e.querySelector('a[href*="ads_premium"]');
        const l=e.innerText.split('\n').map(s=>s.trim()).filter(Boolean);
        const reuse=Number(l.find(x=>/anúncio/.test(x))?.match(/\d+/)?.[0])||1;
        const desc=l.slice(-7).join(' · ').slice(0,260);
        return {u:a?.href,advertiser:a?.innerText.trim(),reuse,desc};
      }).filter(x=>x.u);
      return {title:i>=0?h[1]:'',sales,ads:pick('Anúncios Rodando'),creatives:pick('Criativos Rodando'),seven:pick('Escala 7 Dias'),grid};
    });
  };
  const observePage = async t=>t.playwright.evaluate(()=>{
    const main=document.querySelector('main,[role="main"],#MainContent')??document.body;
    const clean=s=>String(s??'').replace(/\s+/g,' ').trim();
    const vh=document.documentElement.clientHeight;
    const vw=document.documentElement.clientWidth;
    const h=document.documentElement.scrollHeight;
    const pageY=e=>Math.round(e.getBoundingClientRect().top+window.scrollY);
    const shown=e=>{
       const b=e.getBoundingClientRect();
       const s=getComputedStyle(e);
       return b.height>0&&b.width>0&&s.visibility!=='hidden'&&s.display!=='none'&&!e.closest('[hidden],[aria-hidden="true"]');
    };
    const hs=[...main.querySelectorAll('h1,h2,h3,h4')].filter(shown).map(e=>({text:clean(e.innerText).slice(0,260),y:pageY(e),tag:e.tagName})).filter(x=>x.text);
    const sections=[...main.querySelectorAll('section,[id^="shopify-section"],[data-section-id]')].filter(shown).map(e=>{
      const b=e.getBoundingClientRect();
      const head=[...e.querySelectorAll('h1,h2,h3,h4')].filter(shown).slice(0,5).map(x=>clean(x.innerText)).filter(Boolean);
      const lines=e.innerText.split('\n').map(clean).filter(Boolean).slice(0,15);
      const role=e.id||e.getAttribute('data-section-id')||e.tagName;
      return {y:pageY(e),height:Math.round(b.height),heading:head,lines,role};
    }).filter(x=>x.height>=85&&x.height<h*.93).slice(0,65);
    const list=[...document.querySelectorAll('button,[role="button"],a[href],input[type="submit"],._rsi-buy-now-button,.es-popup-button,.es-popup-button-overwrite,.fcod-cta')].filter(shown);
    const ctas=[];
    const call=/\b(compr[aeor]\w*|ped[íi]\w*|pag[aá](?:r|s|do)?|agregar|a[nñ]adir|solicita\w*|realizar pedido|ordena\w*|quiero\s+(mi|comprar|pedir)|ver\s+oferta|carr[io]t[oa]|contra\s?entrega|l[l]ev[ae]lo|hazte con|añade)\b/i;
    for(const e of list){
      const label=clean(e.innerText||e.getAttribute('aria-label')||e.value);
      const css=String(e.className);
      const link=e.getAttribute('href')??'';
      if(!label||label.length>195||!call.test(label)||/pol[ií]tica|WhatsApp|sigue tu pedido|rastrea|seguridad y pago|comentarios|compra hoy, rec[ií]belo/i.test(label))continue;
      const y=pageY(e);
      const kind=/_rsi|releasit/i.test(css)?'Releasit':/es-popup|easysell/i.test(css)?'EasySell':/fcod/i.test(css)?'FastCOD aparente':link.startsWith('#')?'Âncora':/cart|checkout/i.test(link)||e.closest('form[action*="/cart/add"]')?'Carrinho':'CTA';
      const fixed=getComputedStyle(e).position==='fixed'||getComputedStyle(e).position==='sticky'||Boolean(e.closest('[class*="sticky"]'));
      const record={label:label.slice(0,170),y,kind,fixed};
      if(!ctas.some(x=>x.label===record.label&&Math.abs(x.y-y)<10))ctas.push(record);
    }
    const lines=main.innerText.split('\n').map(clean).filter(Boolean).filter(l=>!/\S+@\S+|ha comprado hace|compró hace/.test(l));
    const faq=[...main.querySelectorAll('summary,details button,button[aria-expanded]')].filter(shown).map(e=>clean(e.innerText)).filter(x=>x.includes('?')&&x.length<160);
    const tags=[...document.querySelectorAll('[id*="releasit"],[id*="easysell"],[class*="_rsi-buy-now"],[class*="es-popup"],[class*="fcod"]')].slice(0,20).map(x=>[x.id,Array.from(x.classList).join(' '),shown(x)]);
    const bg=getComputedStyle(main).backgroundColor;
    const fg=getComputedStyle(main).color;
    const where=e=>hs.filter(x=>x.y<=pageY(e)+140).at(-1)?.text??'Topo ou galeria';
    const media=[];
    const animationCandidates=[];
    const genericSrc=(e,attrs)=>attrs.map(k=>e.getAttribute(k)).filter(Boolean);
    const unique=xs=>[...new Set(xs.filter(x=>/^https?:|^\/\//.test(x)).map(x=>new URL(x,location.href).href))];
    for(const [ix,e] of [...document.querySelectorAll('video')].entries()){
      const srcs=unique([e.currentSrc,e.src,...genericSrc(e,['src','data-src','data-video-src']),...[...e.querySelectorAll('source')].flatMap(s=>genericSrc(s,['src','data-src']))]);
      if(shown(e)||srcs.length)media.push({type:'video',index:ix,y:pageY(e),section:where(e),sources:srcs,shown:shown(e),poster:e.getAttribute('poster')});
    }
    for(const [ix,e] of [...document.querySelectorAll('img')].entries()){
      const available=unique([e.currentSrc,e.src,...genericSrc(e,['data-src','data-original','data-lazy','src']),...(e.getAttribute('srcset')??'').split(',').map(x=>x.trim().split(' ')[0])]);
      const srcs=available.filter(x=>/\.gif(?:[?#]|$)|[?&]format=gif|[?&]fm=gif/i.test(x));
      if (srcs.length)media.push({type:'gif',index:ix,y:pageY(e),section:where(e),sources:srcs,shown:shown(e),alt:e.alt?.slice(0,160)});
      else if(e.getBoundingClientRect().width>=105 && available.length){
        const possibly=available.filter(x=>/\.(?:webp|avif|png)(?:[?#]|$)|ezgif|animad|video.*webp/i.test(x));
        if(possibly.length) animationCandidates.push({type:'candidate',priority:possibly.some(x=>/ezgif|animad|video.*webp/i.test(x))?1:0,index:ix,y:pageY(e),section:where(e),sources:possibly,shown:shown(e),alt:e.alt?.slice(0,120)});
      }
    }
    for(const e of [...document.querySelectorAll('iframe, model-viewer, deferred-media, video-component')]){
      const src=genericSrc(e,['src','data-src','data-video-url','data-url']).filter(x=>/youtube|youtu.be|vimeo|\.mp4|cdn\..*video|player\.mux/i.test(x));
      if(src.length)media.push({type:'embed',y:pageY(e),section:where(e),sources:unique(src),shown:shown(e)});
    }
    for(const e of [...main.querySelectorAll('[style*=".gif"]')].filter(shown)){
      const m=(e.getAttribute('style')??'').match(/url\(["']?([^\s"')]+\.gif[^\s"')]*)/i);
      if(m)media.push({type:'gif',y:pageY(e),section:where(e),sources:unique([new URL(m[1],location.href).href]),shown:true,alt:'fundo CSS'});
    }
    const hell=lines.slice(0,14).join(' ');
    const blocker=/only available on mobile|solo est[aá] disponible desde celular|desde tu tel[eé]fono para continuar|access denied|checking your browser|just a moment|password protected|page not found|404 page|this store is unavailable|please enter the password|tienda no est[aá] disponible/i.test(hell) || h<100 || !document.body;
    return {title:clean(document.querySelector('h1')?.innerText)||document.title,text:[...new Set(lines)].join('\n').slice(0,22500),h,vh,vw,blocks:hs,sections,faq:[...new Set(faq)],tags,ctas,media,animationCandidates,bg,fg,blocker};
  });
  const photograph = async(t,d,folder)=>{
    const slices=[];
    for(let top=0;top<d.h;top+=4800){
      const height=Math.min(4800,d.h-top);
      const name='parte-'+(slices.length+1)+'.jpg';
      const q=await t.screenshot(d.h<=10500?{fullPage:true}:{clip:{x:0,y:top,width:d.vw,height}});
      await fs.writeFile(path.join(folder,name),q);
      slices.push({name,y:d.h<=10500?0:top,height:d.h<=10500?d.h:height,width:d.vw});
      if(d.h<=10500)break;
    }
    return slices;
  };
  const inspectForm = async (t, d) => {
    const kinds=new Set(d.tags.flatMap(row=>[row[0],row[1]]).map(s=>/releasit|_rsi/i.test(s)?'Releasit':/easysell|es-popup/i.test(s)?'EasySell':/fcod/i.test(s)?'FastCOD aparente':'').filter(Boolean));
    const tracked=d.ctas.find(x=>['EasySell','Releasit','FastCOD aparente'].includes(x.kind));
    if(!tracked)return {app:[...kinds].join(', '),status:'CTA público sem abertura de formulário identificável com segurança.'};
    const selector=tracked.kind==='Releasit'?'._rsi-buy-now-button':tracked.kind==='EasySell'?'.es-popup-button,.es-popup-button-overwrite':'button.fcod-cta, .fcod-cta[role="button"]';
    const el=t.playwright.locator(selector).filter({visible:true}).first();
    if(!(await el.count()))return {app:tracked.kind,status:'App identificado, acionador sem controle público seguro.'};
    try {
      await el.click({timeoutMs:2600});
      const result=await t.playwright.evaluate(()=>{
        const vis=e=>{const b=e.getBoundingClientRect();const s=getComputedStyle(e);return b.height>0&&b.width>0&&s.visibility!=='hidden'&&s.display!=='none'&&!e.closest('[hidden],[aria-hidden="true"]');};
        const clean=s=>String(s??'').replace(/\s+/g,' ').trim();
        const all=[...document.querySelectorAll('[role="dialog"],dialog,.es-modal,#easysell-modal,[class*="_rsi-modal"],[class*="fcod-modal"],[id*="releasit-cod"],[class*="rsi-app-modal"]')].filter(vis);
        const frame=all.find(e=>e.querySelector('input:not([type=hidden]),select'))??all.find(e=>/pedido|orden|env[ií]o/i.test(e.innerText));
        if(!frame)return {fields:[],offers:[],sections:[],status:'O contêiner do formulário não ficou visível nesta observação.'};
        const fields=[...frame.querySelectorAll('input,select,textarea')].filter(e=>e.type!=='hidden'&&e.type!=='radio'&&e.type!=='checkbox'&&vis(e)).map(e=>{
          const labels=[...(e.labels??[])].map(x=>clean(x.innerText)).filter(Boolean);
          const hint=clean(e.getAttribute('placeholder')??e.getAttribute('aria-label'));
          return {name:labels.join(' / ')||hint||e.name||e.tagName,type:e.type??e.tagName,required:e.required||e.getAttribute('aria-required')==='true'};
        }).slice(0,26);
        const lines=[...new Set(frame.innerText.split('\n').map(clean).filter(Boolean))].filter(x=>!/\S+@\S+/.test(x));
        const offers=lines.filter(x=>/\$[\s\d]|oferta|env[ií]o|total|unidad|adicional|agregar|complement|free|adicion/i.test(x)).slice(0,23);
        const sections=lines.slice(0,26);
        return {fields,offers,sections,status:'Abertura observada sem preenchimento e sem envio.'};
      });
      return {app:tracked.kind,...result};
    } catch(e){return {app:tracked.kind,status:'Abertura não verificável na interface.'};}
  };
  const filesFromPage = async(t,d,folder,save)=>{
    if(!d.media?.length&&!d.animationCandidates?.length)return [];
    const normalized=s=>s.split('?')[0];
    const unique=[];
    const byUrl=new Set();
    for (const m of [...(d.media??[]),...(d.animationCandidates??[]).sort((a,b)=>b.priority-a.priority).slice(0,29)]){
      const id=m.sources[0]?.split('?')[0]??m.type+':'+m.index;
      if(byUrl.has(id))continue;
      byUrl.add(id);
      unique.push(m);
    }
    const out=[];
    const cap=await t.capabilities.get('pageAssets');
    const inv=await cap.list().catch(()=>null);
    const map=new Map();
    for(const m of unique){
      if(!inv||m.type==='embed')continue;
      const f=inv.assets.find(a=>(m.type==='video'?a.kind==='video':a.kind==='image')&&m.sources.some(s=>normalized(a.url)===normalized(s)));
      if(f)map.set(f.id,m);
    }
    let bundle;
    if(map.size){bundle=await cap.bundle({inventoryId:inv.id,assetIds:[...map.keys()]}).catch(()=>null);}
    for(const m of unique){
      const found=(bundle?.assets??[]).find(e=>map.get(e.id)===m);
      let saved=found?.path;
      let issue='';
      if(m.type==='candidate'){
        if(!saved)continue;
        const b=await fs.readFile(saved);
        const isWebP=b.subarray(8,12).toString()==='WEBP'&&b.includes(Buffer.from('ANIM'))&&b.includes(Buffer.from('ANMF'));
        const isPNG=b.subarray(1,4).toString()==='PNG'&&b.includes(Buffer.from('acTL'));
        const isGIF=b.subarray(0,3).toString()==='GIF';
        if(!isWebP&&!isPNG&&!isGIF)continue;
        const name='animacao-'+String(out.length+1).padStart(2,'0')+(isWebP?'.webp':isPNG?'.png':'.gif');
        await fs.copyFile(saved,path.join(folder,name));
        out.push({...m,type:'animacao',file:name,source:found?.url});
        await save(out);
        continue;
      }
      if(!saved && m.type==='video'&&m.index!==undefined&&m.sources.length){
        try{
          saved=await t.playwright.locator('video').nth(m.index).downloadMedia({timeoutMs:6200});
        }catch{issue='A interface não devolveu o arquivo de vídeo no prazo.';}
      }
      if(!saved && m.type==='gif'&&m.index!==undefined){
        try{saved=await t.playwright.locator('img').nth(m.index).downloadMedia({timeoutMs:3800});}
        catch{issue='GIF da página listado, exportação indisponível.';}
      }
      if(saved){
        const ext=(path.extname(saved)|| (m.type==='gif'?'.gif':'.mp4')).toLowerCase();
        const safe=(m.type==='video'&&!['.mp4','.webm','.mov','.m4v','.ogv'].includes(ext))||(m.type==='gif'&&ext!=='.gif');
        if(safe)issue='O arquivo entregue pela interface tem outro formato e ficou fora da contagem de mídia original.';
        else{
          const name=m.type+'-'+String(out.length+1).padStart(2,'0')+ext;
          await fs.copyFile(saved,path.join(folder,name));
          out.push({...m,file:name});
          await save(out);
          continue;
        }
      }
      if(!issue)issue=m.type==='embed'?'Player externo identificado. O download do arquivo original não foi exposto.':'Arquivo original não exposto na interface consultada.';
      out.push({...m,issue});
      await save(out);
    }
    return out;
  };
  const saveBrief=async(d,folder)=>{
    const pag=d.page??{};
    const p=d.target??{};
    const links=(d.screens??[]).map(s=>'- ['+s.name+']('+path.join(folder,s.name)+')');
    const blocks=(pag.blocks??[]).map(x=>'- '+x.text).slice(0,30);
    const ctas=(pag.ctas??[]).map(x=>'- '+x.label+' · altura '+x.y+' · '+x.kind);
    const files=(d.material??[]).map(m=>'- '+m.type+' · '+(m.section??'')+' · '+(m.file??m.issue));
    const text=['# '+p.label,'[Adminer]('+p.admin+') · [Página de venda]('+(d.url??p.sales)+')',
      (d.status??''),'## Capturas',...links,'## Blocos em ordem',...blocks,'## Chamadas de compra',...ctas,
      '## Mídia da página',...files,'## Estado do formulário',JSON.stringify(d.form??{})];
    await fs.writeFile(path.join(folder,'estrutura.md'),text.join('\n\n')+'\n');
  };
  const capture=async(p,stageMedia=false)=>{
    const key='b-'+p.slug;
    const t=await tab('vitrine');
    let old;
    try{old=await read(key+'.json');}catch{}
    if(old?.screens?.length&&!stageMedia&&(!storefrontId||old.page?.vw<600))return [p.slug,'já capturado',old.screens.length,old.page?.media?.length??0,old.page?.ctas?.length??0,old.form?.status];
    if(stageMedia && old?.screens?.length){
       if(old.page?.blocker||(!old.page?.media?.length&&!old.page?.animationCandidates?.length))return [p.slug,'sem mídia exportável',0];
       await open(t,old.url);
       await t.playwright.locator('body').first().waitFor({timeoutMs:3300}).catch(()=>{});
       const now=await observePage(t);
       const merge={...old.page,media:now.media,animationCandidates:now.animationCandidates};
       const save=async out=>{old.material=out;await write(key+'.json',old);await saveBrief(old,old.folder);};
       await filesFromPage(t,merge,old.folder,save);
       if(!old.material)await save([]);
       return [p.slug,old.material?.filter(x=>x.file).length??0,old.material?.length??0];
    }
    const adm=await fromAdminer(p.admin);
    let url=publicPage(adm.sales)?adm.sales:p.sales;
    if(!publicPage(url)) return [p.slug,'sem destino público'];
    const tryPage=async(u)=>{
       await open(t,u);
       await t.playwright.locator('h1,main,body').first().waitFor({timeoutMs:3900}).catch(()=>{});
       return observePage(t);
    };
    let page=await tryPage(url);
    let alternate;
    let firstBlock;
    if(page.blocker&&p.backup?.length){
      firstBlock={url,title:page.title,text:page.text.slice(0,220)};
      const alt=p.backup[0];
      const re=await fromAdminer(alt.admin);
      const u=publicPage(re.sales)?re.sales:alt.sales;
      if(publicPage(u)){
        const altPage=await tryPage(u);
        if(!altPage.blocker){alternate={...alt,adminer:re};page=altPage;url=u;}
        else{await tryPage(url);}
      }
    }
    const landed=await t.url();
    const host=new URL(landed).hostname.replace(/^www\./,'').replace(/\.myshopify\.com$/,'').split('.')[0];
    const folder=path.join(root,'paginas',p.slug+'-'+slug(host));
    await fs.mkdir(folder,{recursive:true});
    const d={target:p,adminer:adm,alternate,firstBlock,folder,url:landed,page,status:page.blocker?'Vitrine limitada por barreira de acesso.':'Vitrine observada.'};
    await write(key+'.json',d);
    try {
      if(page.h>page.vh+80){
        const b=t.playwright.locator('body');
        await b.press('PageDown',{timeoutMs:1800}).catch(()=>{});
        await b.press('Home',{timeoutMs:1800}).catch(()=>{});
        page=await observePage(t);
        d.page=page;
      }
      d.screens=await photograph(t,page,folder);
    } catch(e) {
      d.screenshotIssue=String(e).split('\n')[0];
    }
    await write(key+'.json',d);
    await saveBrief(d,folder);
    d.form=page.blocker?{status:'Não observável na página bloqueada.'}:await inspectForm(t,page);
    await write(key+'.json',d);
    await saveBrief(d,folder);
    return [p.slug,d.screens?.length??0,page.h,page.media?.length??0,page.ctas?.length??0,d.form?.app??'',d.form?.fields?.length??0,page.blocker,page.title];
  };

  const recaptureMobile=async(p,t)=>{
    const key='b-'+p.slug+'.json';
    const d=await read(key);
    if(d.page?.vw<600)return [p.slug,'móvel já salvo',d.screens.length];
    await open(t,d.url);
    await t.playwright.locator('body').first().waitFor({timeoutMs:3000}).catch(()=>{});
    let page=await observePage(t);
    if(page.vw>=600||page.blocker)return [p.slug,'mantida versão desktop',page.vw,page.blocker];
    if(page.h>page.vh+90){
      const b=t.playwright.locator('body');
      await b.press('PageDown',{timeoutMs:1500}).catch(()=>{});
      await b.press('Home',{timeoutMs:1500}).catch(()=>{});
      page=await observePage(t);
    }
    const photos=await photograph(t,page,d.folder);
    d.captureBefore={viewport:d.page.vw,height:d.page.h,ctas:d.page.ctas};
    d.page=page;
    d.screens=photos;
    const n=s=>String(s).split('?')[0];
    const current=[...page.media,...page.animationCandidates];
    for(const m of d.material??[]){
      const sibling=current.find(x=>x.sources.some(a=>m.sources.some(b=>n(a)===n(b))));
      if(sibling){m.y=sibling.y;m.section=sibling.section;m.shown=sibling.shown;}
      else {m.positionFromDesktop=true;}
    }
    await write(key,d);
    await saveBrief(d,d.folder);
    return [p.slug,page.vw,page.h,photos.length,page.ctas.length,page.media.length];
  };
  const retryMedia=async(p,t)=>{
    const key='b-'+p.slug+'.json';
    const d=await read(key);
    await open(t,d.url);
    let live=await observePage(t);
    const body=t.playwright.locator('body');
    for(let i=0;i<Math.min(40,Math.ceil(live.h/live.vh));i++){
      await body.press('PageDown',{timeoutMs:1400}).catch(()=>{});
      if(i%4===3)live=await observePage(t);
    }
    live=await observePage(t);
    const save=async out=>{d.material=out;await write(key,d);await saveBrief(d,d.folder);};
    await filesFromPage(t,{...d.page,media:live.media,animationCandidates:live.animationCandidates},d.folder,save);
    return [p.slug,d.material?.filter(x=>x.file).length??0,d.material?.length??0];
  };
  return {read,write,tab,capture,viewport,observePage,filesFromPage,publicPage,recaptureMobile,retryMedia};

}
