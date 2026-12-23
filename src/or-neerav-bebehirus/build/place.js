var PK='orneerav-place',PM='orneerav-mark',pbusy=true,pmem={};
function pget(k){try{var v=localStorage.getItem(k);if(v)return JSON.parse(v);}catch(e){}return pmem[k]||null;}
function pset(k,v){pmem[k]=v;try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function pmarks(){return Array.prototype.slice.call(document.querySelectorAll('main .u, main h2, main h3'));}
function psig(e){var c=e.cloneNode(true),q=c.querySelectorAll?c.querySelectorAll('sup'):[];for(var i=0;i<q.length;i++)q[i].parentNode.removeChild(q[i]);return (c.textContent||'').replace(/\s+/g,' ').trim().slice(0,70);}
function pfind(d){if(!d)return null;var m=pmarks();if(m[d.i]&&psig(m[d.i])===d.s)return m[d.i];for(var i=0;i<m.length;i++)if(psig(m[i])===d.s)return m[i];return null;}
function pgo(e){if(!e){pbusy=false;return;}pbusy=true;e.scrollIntoView({block:'start'});window.scrollBy(0,-90);setTimeout(function(){pbusy=false;},700);}
function psave(){if(pbusy)return;var m=pmarks(),top=window.scrollY+100;for(var i=0;i<m.length;i++){var r=m[i].getBoundingClientRect();if(r.width>0&&r.bottom+window.scrollY>top){pset(PK,{s:psig(m[i]),i:i});return;}}}
function pshow(){var old=document.querySelector('.u.bm');if(old)old.classList.remove('bm');var e=pfind(pget(PM));if(e)e.classList.add('bm');var b=document.getElementById('pbtn');if(b)b.style.display=e?'block':'none';return e;}
function prestore(){var e=pshow()||pfind(pget(PK));pgo(e);}
(function(){var st=document.createElement('style');st.textContent='.u{cursor:pointer}.u.bm{background:#fff0b8;box-shadow:inset -5px 0 0 #c9971c}#pbtn{position:fixed;bottom:14px;left:14px;z-index:9;font:bold 14px Arial,sans-serif;background:#7a4a1e;color:#fff;border:0;border-radius:18px;padding:8px 14px;cursor:pointer;display:none;box-shadow:0 2px 6px rgba(0,0,0,.3)}@media print{#pbtn{display:none!important}.u.bm{background:none;box-shadow:none}}';document.head.appendChild(st);
var b=document.createElement('button');b.id='pbtn';b.textContent='למקום שסימנתי';b.onclick=function(){pgo(pfind(pget(PM)));};document.body.appendChild(b);
document.addEventListener('click',function(ev){var u=ev.target.closest?ev.target.closest('main .u'):null;if(!u)return;if(String(window.getSelection?window.getSelection():'').length)return;var m=pmarks(),i=m.indexOf(u);if(u.classList.contains('bm'))pset(PM,null);else pset(PM,{s:psig(u),i:i});pshow();});
var ts;window.addEventListener('scroll',function(){clearTimeout(ts);ts=setTimeout(psave,400);},{passive:true});})();
var t;window.addEventListener('resize',function(){clearTimeout(t);var keep=pget(PK);t=setTimeout(function(){pbusy=true;run();pshow();pgo(pfind(keep));},250);});
function pstart(){run();prestore();}
try{(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(pstart,pstart);}catch(e){pstart();}
