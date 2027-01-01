// retouche d'une page CurseForge : window.DS = desc16.json, window.RAW
window.W=window.W||(ms=>new Promise(r=>setTimeout(r,ms)));
window.ED=()=>document.querySelector('.tiptap-content .ProseMirror');
window.EDIT=(id)=>{
  const e=ED().editor, h0=e.getHTML(), D=new DOMParser().parseFromString(h0,'text/html'), log=[]; let img=null;
  const li=t=>[...D.querySelectorAll('li')].filter(x=>x.textContent.replace(/\s+/g,' ').includes(t)).pop();
  for(const o of DS[id]){
    if(o.op==='text'){ const w=D.createTreeWalker(D.body,NodeFilter.SHOW_TEXT); let n,c=0; while(n=w.nextNode()) if(n.data.includes(o.find)){ n.data=n.data.replace(o.find,o.to); c++; } log.push('text '+c); continue; }
    const x=li(o.find); if(!x){ log.push('ABSENT '+o.find); continue; }
    if(o.op==='liset') x.innerHTML='<p>'+o.html+'</p>';
    if(o.op==='li'){ let p=x; for(const t of o.add){ const n=D.createElement('li'); n.innerHTML='<p>'+t+'</p>'; p.after(n); p=n; } }
    if(o.op==='imgafterul'){ const p=D.createElement('p'); p.textContent='§IMG§'; x.closest('ul').after(p); img=o; }
    log.push(o.op+' ok');
  }
  e.commands.setContent(D.body.innerHTML,true); window.IM=img;
  return JSON.stringify({log,avant:h0.length,apres:e.getHTML().length,imgs:[(h0.match(/<img/g)||[]).length,(e.getHTML().match(/<img/g)||[]).length]});
};
window.MARK=()=>{ const e=ED().editor; let r=null; e.state.doc.descendants((n,p)=>{ if(n.isText&&n.text.includes('§IMG§')){ const i=n.text.indexOf('§IMG§'); r=[p+i,p+i+5]; } }); if(!r) return 'pas de marque'; e.commands.focus(); e.commands.setTextSelection({from:r[0],to:r[1]}); return 'marque '+r; };
window.PICK=async()=>{ const b=await (await fetch(RAW+'cf/gif/'+IM.img)).blob(), f=new File([b],IM.img,{type:'image/gif'}); let inp=null; const o=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type==='file') inp=this; else o.call(this); };
  const bt=[...document.querySelectorAll('button,label')].find(x=>x.innerText.trim()==='Upload image'); bt.click(); await W(400); HTMLInputElement.prototype.click=o; inp=inp||document.querySelector('input[type=file]'); if(!inp) return 'pas de champ';
  const d=new DataTransfer(); d.items.add(f); inp.files=d.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await W(6000);
  return JSON.stringify({taille:b.size,imgs:(ED().editor.getHTML().match(/<img/g)||[]).length,marque:ED().innerText.includes('§IMG§'),dialogue:/Insert image URL/.test(document.body.innerText)}); };
'pret'
