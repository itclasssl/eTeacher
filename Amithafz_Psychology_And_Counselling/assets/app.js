
const $=s=>document.querySelector(s),C=window.CFG||JSON.parse($('#cfg').textContent);
const sb=$('.sb');sb.onclick=()=>{const s=$('.s');s.hidden=!s.hidden;sb.setAttribute('aria-expanded',!s.hidden);if(!s.hidden)$('#q').focus()};
$('.menu').onclick=e=>{const o=$('.nav ul').classList.toggle('open');e.currentTarget.setAttribute('aria-expanded',o)};
const q=$('#q'),r=$('#res');
q.oninput=()=>{const v=q.value.trim().toLowerCase();r.replaceChildren();r.hidden=!v;if(!v)return;
 const hit=C.idx.filter(x=>x[0].toLowerCase().includes(v)).slice(0,8);
 for(const [t,h] of hit){const a=document.createElement('a');a.textContent=t;a.href=h;r.append(a)}
 if(!hit.length)r.textContent=C.none};
document.addEventListener('click',e=>{if(!e.target.closest('.s'))r.hidden=true});
const tr=$('.track');
if(tr){const d=[...document.querySelectorAll('.dots button')],pb=$('#pause'),lab=pb.textContent;let i=0,p=matchMedia('(prefers-reduced-motion:reduce)').matches;
 const go=n=>tr.scrollTo({left:((n+d.length)%d.length)*tr.clientWidth}),set=v=>{p=v;pb.textContent=p?pb.dataset.play:lab};
 set(p);pb.onclick=()=>set(!p);
 d.forEach((b,n)=>b.onclick=()=>{set(true);go(n)});
 document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>{set(true);go(i+ +b.dataset.go)});
 tr.onscroll=()=>{i=Math.round(tr.scrollLeft/tr.clientWidth);d.forEach((b,n)=>b.toggleAttribute('aria-current',n==i))};
 setInterval(()=>p||document.hidden||go(i+1),6000)}
const pr=[...document.querySelectorAll('.prof')];
const openP=(c,o)=>{c.classList.toggle('open',o);const b=c.querySelector('.pm');b.setAttribute('aria-expanded',o);b.textContent=o?'Show less':'Show more…';b.setAttribute('aria-label',b.textContent.replace('…','')+' about '+c.querySelector('h3').textContent)};
pr.forEach(c=>{const b=c.querySelector('.pm'),flip=()=>{const o=!c.classList.contains('open');pr.forEach(x=>openP(x,x===c&&o));if(c.getBoundingClientRect().top<0)c.scrollIntoView()};
 c.classList.add('acc');b.hidden=false;b.onclick=flip;c.querySelector('.ph').onclick=flip});
const tb=document.querySelectorAll('.tabs button');
tb.forEach(b=>b.onclick=()=>{tb.forEach(x=>x.setAttribute('aria-pressed',x==b));const c=b.dataset.c;let n=0;
 document.querySelectorAll('.art').forEach(a=>{const ok=c=='all'||a.dataset.c==c;a.hidden=!ok;n+=ok});$('#ae').hidden=!!n});
const tf=$('#tf');
if(tf)tf.oninput=()=>{const v=tf.value.trim().toLowerCase();let t=0;
 document.querySelectorAll('.tg section').forEach(s=>{let n=0;s.querySelectorAll('.chips a').forEach(a=>{const ok=a.dataset.k.includes(v);a.hidden=!ok;n+=ok});s.hidden=!n;t+=n});$('#tn').hidden=!!t};
const f=$('#book');
if(f){const t=new URLSearchParams(location.search).get('topic');if(t)f.message.value=t.slice(0,100);
 f.date.min=new Date().toLocaleDateString('en-CA');
 f.onsubmit=e=>{e.preventDefault();
  const b=['Appointment request'];
  for(const k of ['name','phone','email','service','date','time','language','message'])if(f[k].value)b.push(k[0].toUpperCase()+k.slice(1)+': '+f[k].value);
  const m=encodeURIComponent(b.join('\n'));
  if(e.submitter.value=='mail')location.href='mailto:'+C.mail+'?subject=Appointment%20request&body='+m;
  else location.href='https://wa.me/'+C.wa+'?text='+m}}
