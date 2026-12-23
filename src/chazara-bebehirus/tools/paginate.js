(async function(){
await document.fonts.ready;
const NAVY='#1f3864';
const ORN=`<svg class="orn" viewBox="0 0 220 30"><g stroke="${NAVY}" fill="none" stroke-width="1.5" stroke-linecap="round">
<path d="M22 15 C55 15 62 9 74 9 C84 9 86 19 79 19 C74 19 74 13 78 13"/>
<path d="M198 15 C165 15 158 9 146 9 C136 9 134 19 141 19 C146 19 146 13 142 13"/>
<path d="M88 15 L102 15 M118 15 L132 15"/></g>
<g fill="${NAVY}"><path d="M110 8 L117 15 L110 22 L103 15Z"/>
<path d="M24 15 C18 6 9 6 3 9 C9 11 14 14 24 15Z"/><path d="M24 15 C18 24 9 24 3 21 C9 19 14 16 24 15Z"/>
<path d="M196 15 C202 6 211 6 217 9 C211 11 206 14 196 15Z"/><path d="M196 15 C202 24 211 24 217 21 C211 19 206 16 196 15Z"/>
<circle cx="33" cy="15" r="2"/><circle cx="187" cy="15" r="2"/></g></svg>`;
function corner(tr){return `<g transform="${tr}"><circle cx="7" cy="7" r="3.2" fill="${NAVY}"/><path d="M12 40 C14 24 24 14 40 12 C30 20 20 30 12 40Z" fill="${NAVY}"/><path d="M5 52 C8 30 30 8 52 5" stroke="${NAVY}" stroke-width="1.2" fill="none"/></g>`}
function frame(){const W=595.28,H=841.89,o=18,i=24,c=28;
 return `<svg class="frame" viewBox="0 0 ${W} ${H}"><rect x="${o}" y="${o}" width="${W-2*o}" height="${H-2*o}" fill="none" stroke="${NAVY}" stroke-width="2.4"/>
 <rect x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" fill="none" stroke="${NAVY}" stroke-width=".8"/>
 ${corner(`translate(${c},${c})`)}${corner(`translate(${W-c},${c}) scale(-1,1)`)}${corner(`translate(${c},${H-c}) scale(1,-1)`)}${corner(`translate(${W-c},${H-c}) scale(-1,-1)`)}</svg>`}
const book=document.getElementById('book');
function mkpage(cls){const p=document.createElement('div');p.className='page '+(cls||'');book.appendChild(p);return p;}
// front cover
const C=DATA.cover;
let p=mkpage('cov');
p.innerHTML=frame()+`<div class="bsd">בס״ד</div><div class="in" style="padding-top:150pt">${ORN}
<div class="title" style="margin-top:26pt">חֲזָרָה<br>בִּבְהִירוּת</div><div style="height:24pt"></div>${ORN}
<div style="height:46pt"></div><div class="mas">${C.mas}</div><div class="sub">${C.sub}</div><div class="dafim">${C.dafim}</div></div>
<div class="foot">גְּמָרָא מְסֻדֶּרֶת · עִם שְׁאֵלוֹת לַחֲזָרָה</div>`;
p=mkpage('cov');
p.innerHTML=`<div class="inside">${ORN}<div class="t">לְהֶעָרוֹת וְתִקּוּנִים,<br>וּלְהַזְמָנַת קֻנְטְרֵס זֶה<br>אוֹ קֻנְטְרֵס עַל כָּל מַסֶּכֶת אַחֶרֶת:</div><div class="em">eliezerkremer1@gmail.com</div>${ORN}</div>`;

const PT=4/3; // px per pt
const BODY_TOP=74, NOTES_BOTTOM=842-62, GAP_NOTES=8;
let pageNo=0, cur=null, curAmud=null, deferred=[], overflow=0;
function newPage(hdr){
  if(cur) finish();
  const pg=mkpage('body');pageNo++;
  pg.innerHTML=`<div class="hdr"><span class="hd-daf"></span><span class="hd-t"></span></div><div class="col r"></div><div class="col l"></div><div class="notes"><div class="nt">תורה אור השלם</div><div class="nc"></div></div><div class="pn">${pageNo}</div>`;
  pg.querySelector('.hd-t').innerHTML=`${hdr.name}<span>${hdr.ord}</span><span>${hdr.mas}</span>`;
  cur={pg,hdr,cols:[pg.querySelector('.col.r'),pg.querySelector('.col.l')],ci:0,notes:[],nh:0,els:[],startAmud:curAmud};
  if(deferred.length){cur.notes=deferred.slice();deferred=[];cur.nh=setNotes(cur.notes);}
}
function finish(){
  const first=cur.els.find(e=>e._it&&e._it.t==='line');
  const d=(first&&first._it.a)?first._it.af:cur.startAmud;
  cur.pg.querySelector('.hd-daf').textContent=d?('דף '+d):'';
  for(const c of cur.cols){while(c.lastChild&&c.lastChild.classList.contains('gap'))c.lastChild.remove();}
}
function setNotes(keys){
  const n=cur.pg.querySelector('.notes'),nc=n.querySelector('.nc');
  if(!keys.length){n.classList.remove('on');nc.innerHTML='';return 0;}
  nc.innerHTML=keys.map(k=>`<div class="tn">${DATA.notes[k]}</div>`).join('');
  n.classList.add('on');return n.offsetHeight;
}
function avail(nh){return (NOTES_BOTTOM-BODY_TOP)*PT-(nh?nh+GAP_NOTES*PT:0);}
const isKeep=e=>e.dataset.keep||e.classList.contains('gap');
function make(it){
  const e=document.createElement('div');e._it=it;
  if(it.t==='line'){e.className='ln';e.innerHTML=it.h;if(it.a){const s=document.createElement('span');s.className='amud';s.textContent=it.af===it.a?it.a:(it.af+' '+it.a);e.appendChild(s);}}
  else if(it.t==='gap'){e.className='gap';}
  else {e.className=it.t;e.innerHTML=it.h;}
  if(['lbl','qdaf','qtitle'].includes(it.t)) e.dataset.keep='1';
  return e;
}
function flow(els,notes){ // lay out all els of the page with these notes; true if all fit
  const nh=setNotes(notes), A=avail(nh), cols=cur.cols;
  cols.forEach(c=>c.innerHTML='');
  let ci=0;
  for(const e of els){
    if(e.classList.contains('gap')&&!cols[ci].children.length) continue;
    cols[ci].appendChild(e);
    if(cols[ci].offsetHeight<=A+0.5) continue;
    e.remove();
    if(ci===1) return false;
    const carry=[];while(cols[0].lastElementChild&&isKeep(cols[0].lastElementChild)){carry.unshift(cols[0].lastElementChild);cols[0].lastElementChild.remove();}
    ci=1; carry.forEach(x=>{if(!x.classList.contains('gap'))cols[1].appendChild(x)});
    if(e.classList.contains('gap')) continue;
    cols[1].appendChild(e);
    if(cols[1].offsetHeight>A+0.5) return false;
  }
  cur.nh=nh; cur.ci=cols[1].children.length?1:0; return true;
}
function tryAppend(e){
  const A=avail(cur.nh);let col=cur.cols[cur.ci];
  if(e.classList.contains('gap')&&!col.children.length) return true;
  col.appendChild(e);
  if(col.offsetHeight<=A+0.5) return true;
  e.remove();
  if(cur.ci===1) return false;
  const carry=[];while(col.lastElementChild&&isKeep(col.lastElementChild)){carry.unshift(col.lastElementChild);col.lastElementChild.remove();}
  cur.ci=1;col=cur.cols[1];carry.forEach(x=>{if(!x.classList.contains('gap'))col.appendChild(x)});
  if(e.classList.contains('gap')) return true;
  col.appendChild(e);
  if(col.offsetHeight<=A+0.5) return true;
  e.remove(); return false;
}
function placed(e){cur.els.push(e);const it=e._it;if(it.t==='line'&&it.a)curAmud=it.a;}
function place(it){
  const e=make(it);
  const newN=(it.n||[]).filter((k,i,a)=>!cur.notes.includes(k)&&a.indexOf(k)===i);
  if(!newN.length){ if(tryAppend(e)){placed(e);return;} }
  else {
    const els=cur.els.concat(e);
    if(flow(els,cur.notes.concat(newN))){cur.notes=cur.notes.concat(newN);placed(e);return;}
    if(flow(els,cur.notes)){newN.forEach(k=>{if(!deferred.includes(k))deferred.push(k)});placed(e);return;}
    flow(cur.els,cur.notes);
  }
  if(!cur.els.length){ // does not fit on an empty page: force
    cur.cols[cur.ci].appendChild(e);cur.notes=cur.notes.concat(newN);cur.nh=setNotes(cur.notes);placed(e);overflow++;console.log('OVERFLOW p'+pageNo);return;}
  // move trailing labels/gaps with it to the next page
  const carry=[];while(cur.els.length&&isKeep(cur.els[cur.els.length-1])){const x=cur.els.pop();x.remove();carry.unshift(x._it);}
  newPage(cur.hdr);
  carry.forEach(c=>{if(c.t!=='gap')place(c)});
  place(it);
}
for(const it of DATA.items){
  if(it.t==='newpage'){newPage(it.hdr);continue;}
  place(it);
}
finish();
// padding + back cover
const front=2, total=front+pageNo+1;
const pad=(4-total%4)%4;
for(let i=0;i<pad;i++) mkpage('blank');
p=mkpage('cov back');
p.innerHTML=frame()+`<div class="inside">${ORN}<div class="quote">״וְאֵינוֹ דּוֹמֶה שׁוֹנֶה פִּרְקוֹ מֵאָה פְּעָמִים, לְשׁוֹנֶה פִּרְקוֹ מֵאָה וְאֶחָד״</div><div class="src">(חגיגה ט:)</div>${ORN}</div>`;
window.INFO={bodyPages:pageNo,pad,total:total+pad,overflow};
document.getElementById('measure').remove();
document.body.dataset.done='1';
})();
