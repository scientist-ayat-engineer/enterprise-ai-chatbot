/* Nova – Enterprise AI Support Chatbot · frontend logic */
const $=id=>document.getElementById(id),R=document.documentElement;
const QUICK=["Block my lost card","Refund status","Payment failed","Open a savings account","Talk to a human"];
const CAPS=[["💳","Cards","Block, replace, set limits","Block my lost card"],["🔄","Refunds","Track a refund","Refund status"],["⚡","Payments","Fix failed transfers","Payment failed"],["🏦","Accounts","Open a savings account","Open a savings account"]];
let convs=[],cur=null,busy=false;
function save(){try{localStorage.setItem('nova_chats',JSON.stringify(convs.slice(0,30)))}catch(e){}}
function load(){try{const d=JSON.parse(localStorage.getItem('nova_chats')||'[]');if(Array.isArray(d))convs=d.filter(c=>c&&Array.isArray(c.msgs)&&c.msgs.length)}catch(e){convs=[]}}
const t=()=>new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});
function md(s){s=s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
 s=s.replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\*(.+?)\*/g,'<i>$1</i>');
 const o=[];let l=false;
 s.split('\n').forEach(x=>{if(/^- /.test(x)){if(!l){o.push('<ul>');l=true}o.push('<li>'+x.slice(2)+'</li>')}else{if(l){o.push('</ul>');l=false}o.push(x?x+'<br>':'<br>')}});
 if(l)o.push('</ul>');return o.join('').replace(/(<br>)+$/,'')}
function newChat(){cur={title:'New conversation',msgs:[]};convs.unshift(cur);draw()}
function hero(){const h=document.createElement('div');h.className='hero2';
 h.innerHTML='<div class="horb"></div><h3 class="g">Hi, I\'m Nova</h3><p>Your AI support assistant at Nexora Bank. How can I help today?</p><div class="caps"></div>';
 CAPS.forEach(c=>{const b=document.createElement('button');b.className='cap';b.style.color='inherit';b.innerHTML='<i>'+c[0]+'</i><div style="text-align:left"><b>'+c[1]+'</b><span>'+c[2]+'</span></div>';b.onclick=()=>send(c[3]);h.querySelector('.caps').appendChild(b)});return h}
function row(m){const d=document.createElement('div');d.className='row '+m.r;
 d.innerHTML=(m.r==='b'?'<div class="av">N</div>':'')+'<div class="col"><div class="bub">'+md(m.t)+'</div><div class="meta"><span>'+m.at+'</span></div></div>';
 if(m.r==='b')acts(d);return d}
function acts(d){const a=document.createElement('div');a.className='acts';
 a.innerHTML='<button>⧉ Copy</button><button title="Helpful">👍</button><button title="Not helpful">👎</button>';
 const bs=a.querySelectorAll('button');
 bs[0].onclick=()=>{try{navigator.clipboard.writeText(d.querySelector('.bub').innerText)}catch(e){}bs[0].textContent='✓ Copied';setTimeout(()=>bs[0].textContent='⧉ Copy',1400)};
 bs[1].onclick=()=>{bs[1].classList.toggle('on');bs[2].classList.remove('on')};bs[2].onclick=()=>{bs[2].classList.toggle('on');bs[1].classList.remove('on')};
 d.querySelector('.meta').appendChild(a)}
function draw(){
 save();
 const h=$('hist');h.innerHTML='';
 convs.forEach(c=>{const w=document.createElement('div');w.className='hi'+(c===cur?' on':'');
  const b=document.createElement('button');b.className='t';b.textContent=c.title;b.onclick=()=>{if(busy)return;cur=c;draw();$('side').classList.remove('open')};
  const x=document.createElement('button');x.className='x';x.textContent='✕';x.setAttribute('aria-label','Delete chat');
  x.onclick=e=>{e.stopPropagation();if(busy)return;convs=convs.filter(z=>z!==c);if(!convs.length)newChat();else{if(cur===c)cur=convs[0];draw()}};
  w.append(b,x);h.appendChild(w)});
 const log=$('log');log.innerHTML='';
 if(!cur.msgs.length)log.appendChild(hero());else cur.msgs.forEach(m=>log.appendChild(row(m)));
 log.scrollTop=log.scrollHeight}
const API_BASE=(window.API_BASE||'').replace(/\/$/,'');
async function askNova(c){
 const history=c.msgs.slice(-20).map(m=>({role:m.r==='u'?'user':'assistant',content:m.t}));
 let res;
 try{res=await fetch(API_BASE+'/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages:history})})}
 catch(e){throw new Error("Can't reach the server. Check your connection and try again.")}
 const data=await res.json().catch(()=>({}));
 if(!res.ok)throw new Error(typeof data.detail==='string'?data.detail:'Something went wrong. Please try again.');
 return data.reply}
function send(txt){txt=(txt||'').trim();const e=$('err');
 if(!txt){e.textContent='Please type a message first.';return}
 if(txt.length>2000){e.textContent='Message is too long (max 2000 characters).';return}
 if(busy)return;e.textContent='';busy=true;const c=cur;
 if(c.title==='New conversation')c.title=txt.slice(0,34);
 c.msgs.push({r:'u',t:txt,at:t()});$('in').value='';draw();
 const ty=document.createElement('div');ty.className='row b';ty.innerHTML='<div class="av">N</div><div class="bub typing" style="background:var(--bbub);border:1px solid var(--border)"><span></span><span></span><span></span></div>';
 $('log').appendChild(ty);$('log').scrollTop=1e9;
 askNova(c).then(full=>{
  const m={r:'b',t:full,at:t()};c.msgs.push(m);save();
  if(cur!==c){busy=false;draw();return}
  ty.remove();const r=row({r:'b',t:'',at:m.at});const bub=r.querySelector('.bub'),ac=r.querySelector('.acts');ac.style.visibility='hidden';
  $('log').appendChild(r);const w=full.split(/(\s+)/);let i=0;
  const iv=setInterval(()=>{i+=2;bub.innerHTML=md(w.slice(0,i).join(''));$('log').scrollTop=1e9;
   if(i>=w.length){clearInterval(iv);bub.innerHTML=md(full);ac.style.visibility='visible';busy=false}},28)
 }).catch(err=>{ty.remove();busy=false;e.textContent=err.message||'Something went wrong. Please try again.'})}
$('send').onclick=()=>send($('in').value);
$('in').addEventListener('keydown',e=>{if(e.key==='Enter')send($('in').value)});
$('new').onclick=()=>{if(busy)return;newChat();$('side').classList.remove('open')};
$('menu').onclick=()=>$('side').classList.toggle('open');
QUICK.forEach(q=>{const b=document.createElement('button');b.textContent=q;b.onclick=()=>send(q);$('chips').appendChild(b)});
function icon(){const s=R.dataset.theme==='dark'?'☾':'☀';$('mode').textContent=s;$('mode2').textContent=s}
function tog(){R.dataset.theme=R.dataset.theme==='dark'?'light':'dark';icon()}
$('mode').onclick=tog;$('mode2').onclick=tog;icon();
const ov=$('ov');
function openChat(){ov.classList.add('on');document.body.style.overflow='hidden';setTimeout(()=>$('in').focus(),50)}
function closeChat(){ov.classList.remove('on');document.body.style.overflow=''}
document.querySelectorAll('.open').forEach(b=>b.onclick=openChat);$('close').onclick=closeChat;
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeChat()});
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
$('mic').onclick=()=>{const e=$('err');if(!SR){e.textContent='Voice input is not supported in this browser.';return}
 try{const r=new SR();r.lang='en-US';r.onstart=()=>$('mic').classList.add('rec');r.onend=()=>$('mic').classList.remove('rec');
 r.onresult=ev=>{$('in').value=ev.results[0][0].transcript;send($('in').value)};r.onerror=()=>{e.textContent='Could not use the microphone.'};r.start()}catch(x){e.textContent='Voice input unavailable.'}};
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(x=>io.observe(x));
load();if(convs.length){cur=convs[0];draw()}else newChat();
