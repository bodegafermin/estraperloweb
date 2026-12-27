(function(){
var d=document,h=d.documentElement;h.classList.add('js');
// menú móvil
var b=d.querySelector('.burger'),n=d.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.setAttribute('aria-expanded','false')}})}
// pestañas de la carta (#menu #wine #beer #allergens)
var tabs=[].slice.call(d.querySelectorAll('.tab')),panels=[].slice.call(d.querySelectorAll('.panel'));
function show(id,focus){var ok=false;tabs.forEach(function(t){var on=t.getAttribute('aria-controls')===id;if(on)ok=true;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1});
if(!ok)return;panels.forEach(function(p){p.hidden=p.id!==id})}
tabs.forEach(function(t,i){t.addEventListener('click',function(){show(t.getAttribute('aria-controls'));history.replaceState(null,'','#'+t.getAttribute('aria-controls'))});
t.addEventListener('keydown',function(e){var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!k)return;var x=tabs[(i+k+tabs.length)%tabs.length];x.focus();x.click();e.preventDefault()})});
function fromHash(){var id=location.hash.slice(1);id=({beer:'craft-beer'})[id]||id;if(d.getElementById(id)&&panels.some(function(p){return p.id===id})){show(id);var c=d.getElementById('carta');if(c)c.scrollIntoView()}}
if(tabs.length){show(panels[0].id);fromHash();addEventListener('hashchange',fromHash)}
// obert ara (hora de Barcelona). L-V 18-24, S-D 12-24
var el=d.getElementById('open-now');
if(el){try{var f=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Madrid',weekday:'short',hour:'numeric',hour12:false}).formatToParts(new Date()),w,hr;
f.forEach(function(p){if(p.type==='weekday')w=p.value;if(p.type==='hour')hr=parseInt(p.value,10)%24});
var we=(w==='Sat'||w==='Sun'),open=we?12:18,o=hr>=open;
el.textContent=o?el.dataset.open+' · '+el.dataset.closes+' 24:00':el.dataset.closed+' · '+el.dataset.opens+' '+open+':00';
el.parentNode.classList.toggle('is-open',o)}catch(e){}}
})();
// eines d'accessibilitat + volver arriba
(function(){
var d=document,h=d.documentElement;h.classList.add('js');
var top=d.querySelector('.to-top'),btn=d.querySelector('.a11y-btn'),pan=d.getElementById('a11y-panel');
if(top){var f=function(){top.classList.toggle('show',scrollY>500)};addEventListener('scroll',f,{passive:true});f();
top.addEventListener('click',function(e){e.preventDefault();scrollTo({top:0});history.replaceState(null,'',location.pathname+location.search)})}
if(!btn||!pan)return;
var K='estraperlo-a11y',s={z:0};
try{s=JSON.parse(localStorage.getItem(K))||s}catch(e){}
function apply(){h.style.fontSize=s.z?(100+s.z*12.5)+'%':'';
['contrast','links','font','motion'].forEach(function(k){h.classList.toggle('a-'+k,!!s[k]);pan.querySelector('[data-a11y="'+k+'"]').setAttribute('aria-pressed',!!s[k])})}
function open(o){pan.hidden=!o;btn.setAttribute('aria-expanded',o)}
btn.addEventListener('click',function(){open(pan.hidden)});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pan.hidden){open(false);btn.focus()}});
d.addEventListener('click',function(e){if(!e.target.closest('.a11y'))open(false)});
pan.addEventListener('click',function(e){var k=e.target.getAttribute('data-a11y');if(!k)return;
if(k==='bigger')s.z=Math.min((s.z||0)+1,4);else if(k==='smaller')s.z=Math.max((s.z||0)-1,-1);else if(k==='reset')s={z:0};else s[k]=!s[k];
apply();try{k==='reset'?localStorage.removeItem(K):localStorage.setItem(K,JSON.stringify(s))}catch(e){}});
apply();
})();
