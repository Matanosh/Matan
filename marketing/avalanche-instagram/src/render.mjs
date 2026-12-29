// Renders every still of the Avalanche Instagram kit. Run: node render.mjs
import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('playwright');
const D=path.dirname(fileURLToPath(import.meta.url)),O=path.join(D,'..');
const css=`
@font-face{font-family:S;src:url(fonts/noto-serif-display-latin-500-normal.woff2)}
@font-face{font-family:M;src:url(fonts/montserrat-latin-500-normal.woff2)}
*{box-sizing:border-box;margin:0}body{--b:#070b0c;--t:#fbf7ee;--g:#d9b56c;background:transparent}
.l{--b:#f6f1e7;--t:#15130f;--g:#7d5c1d}
.c{position:relative;overflow:hidden;background:var(--b);color:var(--t);font-family:S;text-align:center}
.c img.p{position:absolute;max-width:none}
.f{position:absolute;inset:0}
.k{position:absolute;inset:56px;border:1.5px solid var(--g);opacity:.62}
.x{position:absolute;left:100px;right:100px}
h1{font-weight:500;font-size:80px;line-height:1.06;letter-spacing:-.005em;text-wrap:balance}
.s{font:500 25px/1.5 M;letter-spacing:.15em;color:var(--g);text-transform:uppercase}
p{font:500 33px/1.5 M;color:var(--t);opacity:.86;text-wrap:balance}
.r{width:96px;height:2px;background:var(--g);margin:26px auto}`;
// img: [file, width px, left, top]; fade: [start%, end%]
const card=({w=1080,h=1350,img,light,fade=[62,86],top,t='',s='',sub='',bottom=108,frame=1,size=80,extra='',edge})=>`<div class="c ${light?'l':''}" style="width:${w}px;height:${h}px">
${img?`<img class=p src="${img[0]}" style="width:${img[1]}px;left:${img[2]}px;top:${img[3]}px">`:''}
<div class=f style="background:linear-gradient(180deg,${top?`var(--b) ${top[0]}%,transparent ${top[1]}%,`:''}transparent ${fade[0]}%,var(--b) ${fade[1]}%)"></div>
${edge?'<div class=f style="background:linear-gradient(90deg,var(--b),transparent 14%,transparent 86%,var(--b))"></div>':''}
${frame?'<div class=k></div>':''}${extra}
<div class=x style="bottom:${bottom}px">${s?`<div class=s style="margin-bottom:16px">${s}</div>`:''}<h1 style="font-size:${size}px">${t}</h1>${sub?`<p style="margin-top:20px">${sub}</p>`:''}</div></div>`;
const logo=(w,y)=>`<img src="logo.png" style="position:absolute;width:${w}px;left:50%;top:${y}px;transform:translateX(-50%)">`;
const P={
'posts/02-flagship':card({light:1,img:['p-005.jpg',1080,0,-125],fade:[77,85],t:'Five minutes.',s:'Peptide Keratin Treatment',bottom:92}),
'posts/03-coffret':card({img:['p-007.jpg',1690,-333,60],top:[3,14],fade:[56,74],t:'Two hundred.<br>Numbered.',s:'New Year limited edition'}),
'posts/05-hair-repair':card({light:1,img:['p-013.jpg',1080,0,-70],fade:[72,88],t:'Keratin, sealed in glass.',size:70,s:'Hair Repair ampoules',bottom:96}),
'posts/07-portrait':card({img:['p-003.jpg',2320,-690,0],fade:[60,85],t:'Made for hair that has been through a lot.',size:68}),
'posts/08-manifesto':card({light:1,fade:[99,100],t:'',extra:`<img src="emblem.png" style="position:absolute;width:150px;left:465px;top:210px;filter:brightness(.72) contrast(1.15)"><div class=x style="top:440px"><h1 style="font-size:96px">We stopped treating the surface.</h1><div class=r style="margin:52px auto"></div><p style="font-size:35px">Short-chain peptides,<br>made to work inside the fibre.</p></div><div class="x s" style="bottom:120px">Avalanche Hair Laboratory</div>`}),
'posts/10-mist':card({img:['p-010.jpg',1300,-110,-90],fade:[66,84],t:'Ten benefits. One mist.',size:76,s:'10 in 1 Leave-In'}),
'posts/11-dual-box':card({light:1,img:['p-014.jpg',1080,0,-185],fade:[81,86],t:'Twelve ampoules.',s:'Salon and home course',bottom:92}),
'posts/12-shampoo':card({img:['p-008.jpg',1180,-50,-75],fade:[60,80],t:'A clean that takes nothing away.',size:70,s:'Salt-free peptide shampoo'}),
'posts/14-scalp':card({light:1,img:['p-012.jpg',1080,0,-70],fade:[72,88],t:'Apply. Leave it there.',size:74,s:'Active peptide ampoules',bottom:96}),
'posts/15-closed-coffret':card({img:['p-006.jpg',1690,-315,60],top:[3,14],fade:[58,76],t:'Something black<br>and gold is coming.',size:74}),
// Carousel: science
'posts/09-science-1':card({img:['p-004.jpg',1430,-175,130],top:[8,24],fade:[50,69],t:'Three layers.<br>One strand.',s:'The peptide science',extra:'',edge:1}),
...Object.fromEntries([['Root','Tri-Peptide Follicle Complex','Acetyl Tetrapeptide-3, Biotinoyl Tripeptide&#8209;1 and Copper Tripeptide&#8209;1. Made for the scalp and the base of the hair.',72,-420],['Cortex','Molecular Cortex Repair','sh-Oligopeptide-78 with hydrolysed keratin and pea peptides. Made for hair weakened by bleach, colour and heat.',50,-900],['Cuticle','Mirror-Shine Cuticle Seal','Hydrolysed silk peptides, golden argan and vitamin&nbsp;E. Smooths the outer layer so it reflects light.',28,-1240]].map(([a,b,c,,x],i)=>[`posts/09-science-${i+2}`,card({img:['p-004.jpg',2300,x,-240],top:[0,18],fade:[24,52],edge:1,t:a,size:140,s:b,sub:c,bottom:190})])),
'posts/09-science-5':card({img:['p-005.jpg',1080,0,-125],fade:[70,84],t:'Start here.',size:74,s:'Peptide Keratin Treatment Effect, 200 ml',bottom:92}),
// Carousel: ritual
'posts/13-ritual-1':card({img:['f-ring.jpg',3192,-798,0],fade:[58,84],t:'The four-step ritual',size:84,s:'Save this one'}),
...Object.fromEntries([['p-008.jpg','Cleanse','Treatment Closer Shampoo','Massage gently into wet hair and scalp for two minutes. Rinse well.'],['p-009.jpg','Rebuild','Nourishing Base Mask','Smooth through towel-dried hair. Wait five to ten minutes. Rinse.'],['p-010.jpg','Protect','10 in 1 Leave-In','Four to six sprays, mid-lengths to ends. Comb. Do not rinse.'],['p-011.jpg','Seal','Spray Hair Serum','Two or three light sprays as the finishing touch.']].map(([f,a,b,c],i)=>[`posts/13-ritual-${i+2}`,card({img:[f,1080,0,20],top:[2,8],fade:[46,70],t:a,size:124,s:`Step ${i+1} of 4 &nbsp;·&nbsp; ${b}`,sub:c,bottom:120})])),
'posts/13-ritual-6':card({img:['p-007.jpg',1690,-333,60],top:[3,14],fade:[54,72],t:'All four, in one coffret.',size:72,s:'Limited to 200',bottom:150}),
// Reel covers (grid crops the middle 3:4 of 9:16)
'reels/01-black-series-cover':card({h:1920,frame:0,img:['f-sweep.jpg',3546,-1330,0],fade:[46,74],t:'Beyond<br>the surface',size:118,bottom:360,s:'Black Series 2027'}),
'reels/04-mask-cover':card({h:1920,frame:0,img:['p-009.jpg',1440,-180,150],top:[5,14],fade:[52,72],t:'Rebuild',size:140,bottom:400,s:'Nourishing Base Mask'}),
'reels/06-liquid-gold-cover':card({h:1920,frame:0,img:['p-011.jpg',1440,-180,190],top:[8,16],fade:[56,74],t:'Liquid gold',size:128,bottom:380,s:'Spray Hair Serum'}),
'profile/profile-picture':`<div class=c style="width:1080px;height:1080px;background:radial-gradient(circle at 50% 42%,#1b2422,#070b0c 70%)"><img src="emblem.png" style="position:absolute;width:700px;left:190px;top:190px"></div>`,
};
// Highlight covers: product cut into the circle
for(const [n,f,w,l,t] of [['black-series','p-005.jpg',1500,-210,250],['coffret','p-006.jpg',2050,-500,470],['ritual','p-009.jpg',1350,-135,290],['ampoules','p-012.jpg',1700,-276,-128],['science','p-004.jpg',2300,-610,330],['salons','p-003.jpg',2800,-1720,170]])
 P['profile/highlight-'+n]=`<div class=c style="width:1080px;height:1920px"><img class=p src="${f}" style="width:${w}px;left:${l}px;top:${t}px"></div>`;
// Transparent text layers for the reels
const T=(k,t,s,size=104)=>P['src/layers/'+k]=`<div class=c style="width:1080px;height:1920px;background:none"><div class=x style="top:1290px;left:80px;right:80px">${s?`<div class=s style="margin-bottom:18px;font-size:27px">${s}</div>`:''}<h1 style="font-size:${size}px">${t}</h1></div></div>`;
T('a','Beyond the surface','');T('b','Five minutes','Peptide Keratin Treatment');T('c','Cleanse','Treatment Closer Shampoo');T('d','Rebuild','Nourishing Base Mask');T('e','Protect','10 in 1 Leave-In');T('f','Seal','Spray Hair Serum');T('g','Nourish your hair<br>to perfection','',88);T('h','200 numbered','New Year limited edition');T('m1','Bleached. Coloured.<br>Heat-styled.','',88);T('s1','The last ten seconds<br>of your routine','',84);T('s2','Liquid gold','Spray Hair Serum');
P['src/layers/fade']='<div style="width:1080px;height:1920px;background:linear-gradient(180deg,rgba(7,11,12,.35),transparent 12%,transparent 50%,rgba(7,11,12,.74) 68%,#070b0c 82%)"></div>';
P['src/layers/end']=`<div class=c style="width:1080px;height:1920px">${logo(760,760)}<div class=x style="top:1080px"><div class=r></div><div class=s style="font-size:29px">Black Series 2027</div></div></div>`;
const only=process.argv[2];fs.mkdirSync(D+'/layers',{recursive:true});
const b=await chromium.launch(),jobs=Object.entries(P).filter(([k])=>!only||k.includes(only));
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(let j;j=jobs.shift();){const tmp=D+'/.'+j[0].replaceAll('/','_')+'.html';fs.writeFileSync(tmp,`<!doctype html><meta charset=utf-8><style>${css}</style>${j[1]}`);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);
 const png=j[0].startsWith('src');await p.locator('body>div').screenshot({path:`${O}/${j[0]}.${png?'png':'jpg'}`,...(png?{omitBackground:true}:{type:'jpeg',quality:93})});fs.unlinkSync(tmp)}}));
await b.close();
