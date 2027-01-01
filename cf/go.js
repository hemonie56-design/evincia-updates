// publication sur CurseForge : à coller dans la page « Upload New File » (outil de travail, repris à chaque lot)
window.IDS={DuoQuest:1781917,CarnetAventure:1765427,FarmCoach:1767995,BeastMode:1816565,ManaBreak:1807195,TankRadar:1855726,EvinciaUI:1890255,CozyCamp:1880466,TightLines:1880476,ScenicRoute:1880458,StickyFingers:1893992,BattleScars:1898216,WildHeart:1919193,FelPact:1920066};
window.W=ms=>new Promise(r=>setTimeout(r,ms));
window.PREP=async(k)=>{
  const v=NT.v[k], n=k+'-'+v+'.zip';
  if(!location.hash.includes('/'+IDS[k]+'/files/create')){ location.hash='#/projects/'+IDS[k]+'/files/create'; await W(3500); }
  const b=await (await fetch(RAW+n)).blob(); const f=new File([b],n,{type:'application/zip'});
  let inp=null; const o=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type==='file') inp=this; else o.call(this); };
  [...document.querySelectorAll('button')].find(x=>x.innerText.trim()==='Choose File').click(); await W(300); HTMLInputElement.prototype.click=o;
  inp=inp||document.querySelector('input[type=file]'); if(!inp) return 'pas de champ fichier';
  const d=new DataTransfer(); d.items.add(f); inp.files=d.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await W(1200);
  const e=document.querySelector('.tiptap-content .ProseMirror')||document.querySelector('.tiptap.ProseMirror'); e.editor.commands.setContent(NT.notes[k],true); await W(900);
  return JSON.stringify({k,n,taille:b.size,page:document.title,notes:e.innerText.length,bouton:[...document.querySelectorAll('button')].filter(x=>x.innerText.trim()==='Add File').map(x=>x.disabled)});
};
'pret'
