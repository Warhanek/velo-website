const NS='http://www.w3.org/2000/svg';
const VC={good:'var(--good)',ok:'var(--ok)',caut:'var(--caut)',unk:'var(--unk)',avoid:'var(--avoid)'};
const VL={good:'Spring or snow-fed',ok:'Clear-water river, filter',caut:'Mixed, only if clear',unk:'Not verified',avoid:'Glacial-tinted, avoid'};
const SC={p:'var(--pave)',g:'var(--road)'};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad=34;
const map=document.getElementById('map');
map.setAttribute('viewBox',`${-pad} ${-pad} ${D.W+2*pad} ${D.H+2*pad}`);
let svg='';
let seg=[],cls=null;
const flush=()=>{ if(seg.length>1) svg+=`<polyline points="${seg.join(' ')}" fill="none" stroke="${SC[cls]}" stroke-width="${cls==='p'?6:3.2}" stroke-linecap="round" stroke-linejoin="round"/>`; };
for(const [x,y,k,c] of D.route){ if(c!==cls){ flush(); const last=seg[seg.length-1]; seg=last?[last]:[]; cls=c; } seg.push(x+','+y); }
flush();
const rk=k=>D.route.reduce((a,b)=>Math.abs(b[2]-k)<Math.abs(a[2]-k)?b:a);
{ const h=rk(145); svg+=`<text x="${h[0]-24}" y="${h[1]+4}" text-anchor="end">Hekla: no natural water, km 98–157</text>`; }
// POIs: huts and start as squares, feeds as diamonds
for(const p of D.pois){ const [x,y]=p.xy; svg+= p.feed ? `<rect x="${x-6}" y="${y-6}" width="12" height="12" fill="var(--ink)" stroke="var(--panel)" stroke-width="2" transform="rotate(45 ${x} ${y})"/>` : `<rect x="${x-5}" y="${y-5}" width="10" height="10" fill="var(--panel)" stroke="var(--ink)" stroke-width="2"/>`; }
const poiLab={'Start / finish Hvolsvöllur':[-4,-18,'start','Start / finish Hvolsvöllur'],'Feed 1 · water + nutrition':[12,24,'start','Feed 1 km 30'],'Feed 5 · water + nutrition':[-12,-14,'end','Feed 5 km 166'],'Feed 2 · 4 h cut-off':[16,6,'start','Feed 2 km 58'],'Feed 3 · drop bag, 7 h cut-off':[-18,8,'end','Feed 3 + drop bag km 98'],'Feed 4 · 10.5 h cut-off':[0,-16,'middle','Feed 4 km 136'],'Landmannahellir hut':[6,-12,'end','Landmannahellir hut']};
for(const p of D.pois){ const o=poiLab[p.name]; if(!o) continue; svg+=`<text class="poi" x="${p.xy[0]+o[0]}" y="${p.xy[1]+o[1]}" text-anchor="${o[2]||'start'}">${esc(o[3]||p.name)}</text>`; }
// water markers
const ord={unk:0,ok:1,avoid:2,caut:3,good:4};
D.water.map((w,i)=>[w,i]).sort((a,b)=>ord[a[0].v]-ord[b[0].v]).forEach(([w,i])=>{ const [x,y]=w.xy; svg+=`<g class="w" tabindex="0" data-i="${i}" aria-label="${esc(w.name)}, km ${w.km}, ${VL[w.v]}"><circle cx="${x}" cy="${y}" r="9" fill="${VC[w.v]}" stroke="var(--panel)" stroke-width="2.5"/></g>`; });
const lab={'Fiská':[14,16,'start','Fiská'],'Eystri-Rangá':[14,4],'Hraunkvísl':[0,-16,'middle']};
const callout=(t1,t2)=>{ const c=D.cross.find(c=>c.km===82.55); const [x,y]=c.xy; return `<line x1="${x+8}" y1="${y+10}" x2="${x+70}" y2="${y+84}" stroke="var(--mute)" stroke-width="1.5"/><text x="1030" y="${y+104}" text-anchor="end">${esc(t1)}</text>`+(t2?`<text x="1030" y="${y+122}" text-anchor="end">${esc(t2)}</text>`:''); };
const DC={dry:'var(--dry)',small:'var(--small)',shallow:'var(--shal)',medium:'var(--med)',deep:'var(--deep)',braided:'var(--brd)'};
const DL={dry:'Bridge or culvert',small:'Small or seasonal stream, no depth data',shallow:'Shallow, under about 30 cm',medium:'Shin-deep, about 20–40 cm',deep:'Deep: hub to knee, 35–60 cm',braided:'Long braided wade'};
const dord={dry:0,small:1,shallow:2,braided:3,medium:4,deep:5};
let base=svg,lw='',ld='';
// water layer: markers already in svg, split them out
{ const m=svg.indexOf('<g class="w"'); base=svg.slice(0,m); lw=svg.slice(m); }
lw+=callout('Spring-fed Helliskvísl system,','best water, km 82–97');
for(const w of D.water){ const o=lab[w.name]; if(!o) continue; lw+=`<text x="${w.xy[0]+o[0]}" y="${w.xy[1]+o[1]}" text-anchor="${o[2]||'start'}">${esc(o[3]||w.name)}</text>`; }
D.cross.map((c,i)=>[c,i]).sort((a,b)=>dord[a[0].cls]-dord[b[0].cls]).forEach(([c,i])=>{ const [x,y]=c.xy; const r={dry:5,small:5,shallow:6.5,braided:8,medium:8.5,deep:11}[c.cls];
 ld+= c.cls==='dry' ? `<g class="w" tabindex="0" data-c="${i}" aria-label="${esc(c.name)}, km ${c.km}, ${DL[c.cls]}"><rect x="${x-r}" y="${y-r}" width="${2*r}" height="${2*r}" rx="1.5" fill="${DC[c.cls]}" stroke="var(--panel)" stroke-width="2"/></g>`
 : `<g class="w" tabindex="0" data-c="${i}" aria-label="${esc(c.name)}, km ${c.km}, ${DL[c.cls]}">${c.cls==='deep'?`<circle cx="${x}" cy="${y}" r="${r+6}" fill="none" stroke="var(--deep)" stroke-width="2.5" opacity=".55"/>`:''}<circle cx="${x}" cy="${y}" r="${r}" fill="${DC[c.cls]}" stroke="var(--panel)" stroke-width="2"/></g>`; });
const dlab=[[15.04,'Fiská ×2, km 15 and 178.9',16,18,'start']];
ld+=callout('Rauðfossakvísl km 82.5: deep','Helliskvísl + Rauðfossakvísl km 97: shin');
for(const [k,t,dx,dy,an] of dlab){ const c=D.cross.find(c=>c.km===k); if(c) ld+=`<text x="${c.xy[0]+dx}" y="${c.xy[1]+dy}" text-anchor="${an}">${esc(t)}</text>`; }
map.innerHTML=base+`<g id="ld">${ld}</g><g id="lw" style="display:none">${lw}</g>`;
const setL=(d)=>{ document.getElementById('ld').style.display=d?'':'none'; document.getElementById('lw').style.display=d?'none':''; document.getElementById('kd').hidden=!d; document.getElementById('kw').hidden=d; document.getElementById('bd').setAttribute('aria-pressed',d); document.getElementById('bw').setAttribute('aria-pressed',!d); tip.style.opacity=0; };
document.getElementById('bd').addEventListener('click',()=>setL(true)); document.getElementById('bw').addEventListener('click',()=>setL(false));
const vbW=D.W+2*pad;const fit=()=>map.style.setProperty('--fs',(13*vbW/Math.max(300,map.clientWidth)).toFixed(1)+'px');const mo=new ResizeObserver(fit);mo.observe(map);
const show=(g)=>{ if(g.dataset.c!==undefined){ const c=D.cross[+g.dataset.c]; tip.innerHTML=`<b>${esc(c.name)} · km ${c.km}</b>${esc(c.dt||DL[c.cls])} · ${esc(c.kind)}${c.note?'<br>'+esc(c.note):''}`; } else { const w=D.water[+g.dataset.i]; tip.innerHTML=`<b>${esc(w.name)} · km ${w.km}</b>${esc(VL[w.v])}<br>${esc(w.note)}<br><small>${esc(w.kind)}</small>`; }
 const r=g.getBoundingClientRect(), b=box.getBoundingClientRect(); let left=r.left-b.left+14, top=r.top-b.top+14;
 tip.style.opacity=1; const tw=tip.offsetWidth, th=tip.offsetHeight; if(left+tw>b.width-8) left=Math.max(8,r.left-b.left-tw-8); if(top+th>b.height-8) top=Math.max(8,r.top-b.top-th-8);
 tip.style.left=left+'px'; tip.style.top=top+'px'; };
const hide=()=>{tip.style.opacity=0};
map.querySelectorAll('.w').forEach(g=>{ g.addEventListener('mouseenter',()=>show(g)); g.addEventListener('mouseleave',hide); g.addEventListener('focus',()=>show(g)); g.addEventListener('blur',hide); g.addEventListener('click',()=>show(g)); });

// fords table: wades and named crossings, small streams summarised
{ const rows=[]; let small=0;
  for(const c of D.cross){ if(c.cls==='small'||(c.cls==='dry'&&/^(Stream|Unnamed)/.test(c.name))){ if(c.cls==='small') small++; continue; }
    const last=rows[rows.length-1]; if(last&&c.cls===last.cls&&((last.name===c.name&&c.km-last.km1<8)||c.km-last.km1<0.2)){ if(last.name!==c.name&&!last.name.includes(c.name)) last.name+=' + '+c.name; last.km1=c.km; last.n++; continue; }
    rows.push({...c, km1:c.km, n:1}); }
  const DT={dry:'Dry feet',shallow:'Under 30 cm',medium:'20–40 cm',deep:'35–60 cm',braided:'Braided, long'};
  document.getElementById('frows').innerHTML=rows.map(r=>`<tr><td class="km">${r.km}${r.km1!==r.km?'–'+r.km1:''}</td><td><b>${esc(r.name)}</b></td><td><span class="tag ${r.cls}">${esc(r.dt||DT[r.cls])}</span></td><td>${esc(r.note)}${r.src?`<br><small>Source: ${esc(r.src)}</small>`:''}</td><td>${esc(r.kind)}</td></tr>`).join('')
   + `<tr><td class="km">—</td><td><b>Small and seasonal stream fords</b> <small>×${small}</small></td><td><span class="tag small">No data</span></td><td>Unnamed or minor streams mapped as fords or track crossings, including Fiská's side arm and Vatnsdalslækur next to both Fiská fords; usually ankle-deep or dry in summer</td><td>Ford</td></tr>`; }
document.getElementById('rows').innerHTML=D.water.map(w=>`<tr><td class="km">${w.km}</td><td><b>${esc(w.name)}</b></td><td><span class="tag ${w.v}">${esc(VL[w.v])}</span></td><td>${esc(w.note)}${w.src?`<br><small>Source: ${esc(w.src)}</small>`:''}</td><td>${esc(w.kind)}</td></tr>`).join('');

// profile
const prof=document.getElementById('prof');
const drawP=()=>{ if(prof.clientWidth<120) return; const W=prof.clientWidth, H=210, L=40, R=8, T=24, B=46; const maxK=D.maxK, maxE=1000;
 const X=k=>L+(W-L-R)*k/maxK, Y=e=>T+(H-T-B)*(1-e/maxE);
 let s='';
 for(const [a,b] of [[15,82.5],[97.2,178.9]]){ s+=`<rect x="${X(a)}" y="${T}" width="${X(b)-X(a)}" height="${H-T-B}" fill="var(--avoid)" opacity=".16"/>`; s+=`<text x="${(X(a)+X(b))/2}" y="${T+14}" text-anchor="middle">${W<520?'no clear water':'no confirmed clear water'}</text>`; }
 const pts=D.elev.map((e,k)=>`${X(k).toFixed(1)},${Y(e).toFixed(1)}`).join(' ');
 s+=`<polygon points="${X(0)},${Y(0)} ${pts} ${X(D.elev.length-1)},${Y(0)}" fill="var(--line)"/><polyline points="${pts}" fill="none" stroke="var(--ink)" stroke-width="1.5"/>`;
 for(const m of [0,500,1000]) s+=`<text x="${L-6}" y="${Y(m)+4}" text-anchor="end">${m}</text>`;
 for(const [a,b] of [[0,8],[185.9,193.9]]) s+=`<rect x="${X(a)}" y="${H-B+3}" width="${Math.max(3,X(b)-X(a))}" height="6" fill="var(--pave)"/>`;
 for(const c of D.cross){ const tall=c.cls==='deep'?14:c.cls==='medium'?10:7; s+=`<line x1="${X(c.km)}" x2="${X(c.km)}" y1="${H-B+12}" y2="${H-B+12+tall}" stroke="${DC[c.cls]}" stroke-width="${c.cls==='deep'?3:1.5}"/>`; }
 for(const p of D.pois.filter(p=>p.feed)){ const x=X(p.km); s+=`<rect x="${x-5}" y="${T-15}" width="10" height="10" fill="var(--ink)" transform="rotate(45 ${x} ${T-10})"><title>${esc(p.name)} km ${p.km}</title></rect>`; }
 for(const w of D.water){ const e=D.elev[Math.round(w.km)]; s+=`<circle cx="${X(w.km)}" cy="${Y(e)}" r="4.5" fill="${VC[w.v]}" stroke="var(--panel)" stroke-width="1.5"><title>${esc(w.name)} km ${w.km}</title></circle>`; }
 const step=W<500?50:25; for(let k=0;k<=maxK;k+=step) s+=`<text x="${X(k)}" y="${H-6}" text-anchor="middle">${k}</text>`;
 prof.setAttribute('viewBox',`0 0 ${W} ${H}`); prof.setAttribute('height',H); prof.innerHTML=s; };
const ro=new ResizeObserver(drawP); ro.observe(prof);
