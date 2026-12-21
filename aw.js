document.addEventListener('DOMContentLoaded',()=>{
 const menu=document.querySelector('.menu'),nav=document.querySelector('.nav');
 if(menu && nav) menu.addEventListener('click',()=>{let open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));});
 document.querySelectorAll('[data-filter]').forEach(btn=>btn.addEventListener('click',()=>{document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));document.querySelectorAll('[data-role]').forEach(card=>{card.hidden=btn.dataset.filter!=='all'&&card.dataset.role!==btn.dataset.filter});}));
 const form=document.querySelector('#career-form');if(form)form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;const values=Object.fromEntries(new FormData(form));const text=Object.entries(values).map(([k,v])=>k+': '+v).join('\n');const blob=new Blob(['Alliance World — черновик заявки\n\n'+text],{type:'text/plain;charset=utf-8'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='Alliance_World_application.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),500);document.querySelector('#form-result').textContent='Черновик скачан. Данные не отправлены. Отправка станет доступна после подключения официальной формы.'});
});
document.addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('[data-switcher]').forEach(group=>{
  const choices=[...group.querySelectorAll('[data-choice]')],panels=[...group.querySelectorAll('[data-panel]')];
  choices.forEach(button=>button.addEventListener('click',()=>{
   choices.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
   panels.forEach(panel=>panel.hidden=panel.dataset.panel!==button.dataset.choice);
  }));
 });
 document.querySelectorAll('[data-copy]').forEach(button=>button.addEventListener('click',async()=>{
  const text=document.getElementById(button.dataset.copy)?.textContent.trim(),status=document.getElementById('copy-result');
  if(!text)return;
  try{await navigator.clipboard.writeText(text);status.textContent='Описание скопировано.'}
  catch{const selection=window.getSelection(), range=document.createRange();range.selectNodeContents(document.getElementById(button.dataset.copy));selection.removeAllRanges();selection.addRange(range);status.textContent='Текст выделен. Скопируйте его с клавиатуры или через меню.'}
 }));
});
