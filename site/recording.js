// Independent exhibition controls. No app backend, persistence or model calls.
const studyData=JSON.parse(document.querySelector('#anchor-data').textContent).samples;
const heroImage=document.querySelector('#study-image');
document.querySelectorAll('[data-study]').forEach(button=>button.addEventListener('click',()=>{
 const sample=studyData.find(s=>s.id===button.dataset.study);
 if(!sample)return;
 document.querySelectorAll('[data-study]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 heroImage.src=new URL(sample.image,heroImage.src).href;
 heroImage.alt=sample.name;
 document.querySelector('#study-name').textContent=sample.name;
}));
document.querySelectorAll('[data-recording]').forEach(button=>{
 const frame=button.nextElementSibling;
 const stop=()=>{frame.replaceChildren();button.textContent=button.dataset.play;button.setAttribute('aria-pressed','false');};
 button.setAttribute('aria-pressed','false');
 button.addEventListener('click',()=>{
  if(frame.firstChild){stop();return;}
  const image=document.createElement('img');image.src=button.dataset.recording;image.alt=button.dataset.play;
  frame.replaceChildren(image);button.textContent=button.dataset.stop;button.setAttribute('aria-pressed','true');
 });
 button.closest('details').addEventListener('toggle',event=>{if(!event.target.open)stop();});
});
function revealHash(){if(!location.hash)return;let target;try{target=document.getElementById(decodeURIComponent(location.hash.slice(1)));}catch{return;}if(!target)return;for(let p=target.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;target.scrollIntoView();}
window.addEventListener('hashchange',revealHash);revealHash();
if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver'in window){
 const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('reveal-visible');observer.unobserve(entry.target);}});},{threshold:.08});
 document.querySelectorAll('.exhibit-section').forEach(section=>{section.classList.add('reveal-pending');observer.observe(section);});
}
