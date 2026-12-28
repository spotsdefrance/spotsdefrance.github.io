// Slow Corner : coller ce code dans l'outil JavaScript, onglet studio.youtube.com/channel/UCyceQuXbA7ahTiZ7mLeErIA (tableau de bord).
// 1) preparer('slug') sans attendre, puis lire etat.slug.etape (environ 2 min, faire une capture au milieu pour reveiller l'onglet)
// 2) a « CLIQUER LE JOUR » : VRAI clic (outil computer) sur le jour, verifie sur une capture ; un clic JavaScript ne marche pas
// 3) valider('slug') : met l'heure, controle la date et programme. Un rechargement de la page efface tout ce code.
window.S=ms=>new Promise(r=>setTimeout(r,ms));window.q=s=>document.querySelector(s);window.vis=s=>[...document.querySelectorAll(s)].find(b=>b.offsetParent);
window.jusqua=async(f,ms,nom)=>{const t=Date.now();while(Date.now()-t<ms){const v=await f();if(v)return v;await S(400)}throw new Error('délai dépassé : '+nom)};
window.COM=window.COM||'slowcorner';/* mettre ici le hash du dernier commit : la branche peut rester en cache 5 min */window.RAW='https://raw.githubusercontent.com/spotsdefrance/spotsdefrance.github.io/';window.FIN='ytcp-video-share-dialog,ytcp-uploads-still-processing-dialog';window.MOIS=['janv','févr','mars','avr','mai','juin','juil','août','sept','oct','nov','déc'];window.etat=window.etat||{};
window.fermer=async()=>{const c=[...document.querySelectorAll(FIN)].flatMap(d=>[...d.querySelectorAll('#close-button,#close-icon-button')]).find(x=>x.offsetParent);if(c){c.click();await S(1800)}};
window.preparer=async k=>{const e=etat[k]={etape:'début'};try{
 if(!location.pathname.includes('UCyceQuXbA7ahTiZ7mLeErIA'))throw new Error('mauvaise chaîne');
 const v=(await(await fetch(RAW+COM+'/file.json?'+Date.now())).json()).find(x=>x.slug===k);if(!v||v.statut!=='à publier')throw new Error('absente ou déjà envoyée');
 if(new Date(v.sortie.replace(' ','T'))<new Date(Date.now()+1800000))throw new Error('sortie passée ou trop proche');
 if(vis('ytcp-uploads-dialog #title-textarea #textbox'))throw new Error('une fiche est déjà ouverte');
 e.etape='lecture';const P=[];for(let i=0;i<v.parts;i++){const r=await fetch(RAW+'slowcorner-depot/'+k+'_'+String(i).padStart(2,'0')+'?'+v.sha);if(!r.ok)throw new Error('morceau '+i+' : '+r.status);P.push(await r.arrayBuffer())}
 const b=new Blob(P,{type:'video/mp4'}),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',await b.arrayBuffer()))].map(x=>x.toString(16).padStart(2,'0')).join('').slice(0,16);if(h!==v.sha)throw new Error('fichier abîmé '+h);
 const mi=await(await fetch(RAW+'slowcorner-depot/'+k+'.jpg?'+v.sha)).blob();await fermer();
 (vis('#upload-icon')||q('#upload-icon')).click();e.etape='envoi';const i=await jusqua(()=>q('ytcp-uploads-file-picker input[type=file]'),40000,'fenêtre import');await S(1200);
 let dt=new DataTransfer();dt.items.add(new File([b],'slow-corner-'+k+'.mp4',{type:'video/mp4'}));i.files=dt.files;i.dispatchEvent(new Event('change',{bubbles:true}));
 const T=await jusqua(()=>{const l=[...document.querySelectorAll('ytcp-uploads-dialog .error-short,ytcp-uploads-dialog .error-area')].map(x=>x.innerText.trim()).find(x=>/limite|limit/i.test(x));if(l)throw new Error('YOUTUBE : '+l);const x=vis('ytcp-uploads-dialog #title-textarea #textbox');return x&&x.innerText.trim()&&x},240000,'fiche ou limite YouTube');await S(1500);
 const D=q('ytcp-uploads-dialog #description-textarea #textbox'),put=(el,t)=>{el.focus();document.execCommand('selectAll');document.execCommand('insertText',false,t)};put(T,v.titre);await S(700);put(D,v.description);await S(700);
 const mf=q('ytcp-uploads-dialog input#file-loader');if(mf){dt=new DataTransfer();dt.items.add(new File([mi],k+'.jpg',{type:'image/jpeg'}));mf.files=dt.files;mf.dispatchEvent(new Event('change',{bubbles:true}));await S(4000);e.miniature=!!vis('ytcp-uploads-dialog ytcp-thumbnail-uploader img, ytcp-uploads-dialog ytcp-thumbnail-editor img')}else e.miniature='champ introuvable';
 const m=q('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]');m.scrollIntoView();m.click();await S(700);
 e.lien=await jusqua(()=>[...document.querySelectorAll('ytcp-uploads-dialog a')].map(a=>a.href).find(h=>/youtu\.be\//.test(h)),120000,'lien');
 if(T.innerText.trim()!==v.titre||!D.innerText.startsWith(v.description.slice(0,20))||m.getAttribute('aria-checked')!=='true')throw new Error('fiche mal remplie : '+T.innerText);
 document.activeElement.blur();await S(600);await jusqua(()=>/termin|Traitement|Vérification|HD/i.test(q('ytcp-uploads-dialog .progress-label')?.innerText||''),240000,'fin envoi');
 for(let j=0;j<3;j++){q('ytcp-uploads-dialog #next-button').click();await S(1500)}
 const[jour,heure]=v.sortie.split(' '),[A,M,J]=jour.split('-').map(Number);(await jusqua(()=>vis('#second-container-expand-button'),15000,'bloc Programmer')).click();await S(1500);(await jusqua(()=>vis('#datepicker-trigger'),10000,'choix de la date')).click();await S(1500);
 const d=await jusqua(()=>{const mo=[...document.querySelectorAll('ytcp-date-picker .calendar-month')].find(x=>{const l=x.textContent.trim().toLowerCase();return l.startsWith(MOIS[M-1])&&l.slice(0,14).includes(String(A))});return mo&&[...mo.querySelectorAll('.calendar-day')].find(x=>x.textContent.trim()===String(J))},15000,'jour introuvable');
 d.scrollIntoView({block:'center'});await S(700);const r=d.getBoundingClientRect();Object.assign(e,{etape:'CLIQUER LE JOUR',titre:v.titre,heure,attendu:J+' '+MOIS[M-1],annee:A,clic:[r.x+r.width/2,r.y+r.height/2].map(Math.round),fenetre:[innerWidth,innerHeight]});
}catch(x){e.erreur=String(x)}return e};
window.valider=async k=>{const e=etat[k];try{if(!e||e.etape!=='CLIQUER LE JOUR')throw new Error('preparer() pas terminé');
 const i=vis('#time-of-day-container input');i.focus();i.select();document.execCommand('insertText',false,e.heure);await S(500);i.dispatchEvent(new Event('change',{bubbles:true}));i.blur();await S(1500);
 const D=vis('#datepicker-trigger').innerText.trim().toLowerCase(),H=vis('#time-of-day-container input').value;if(!D.startsWith(e.attendu)||!D.includes(String(e.annee))||H!==e.heure)throw new Error('date ou heure fausse : '+D+' '+H);
 const b=q('ytcp-uploads-dialog #done-button');if(!/programmer/i.test(b.innerText))throw new Error('bouton inattendu : '+b.innerText);b.click();e.etape='programmation';await S(3500);
 // avis habituel, sans probleme signale : on l'accepte car la sortie est plus tard ; tout autre avis arrete tout
 const w=vis('ytcp-prechecks-warning-dialog #primary-action-button');if(w){const x=[...document.querySelectorAll('tp-yt-paper-dialog')].filter(d=>d.offsetParent&&d.innerText.includes('cours de vérification'));if(!x.length)throw new Error('avis inconnu : le lire sur une capture');w.click();e.avis='vérification en cours'}
 await jusqua(()=>[...document.querySelectorAll(FIN)].some(d=>d.innerText.includes(e.titre.slice(0,20))),120000,'confirmation');e.etape='programmée';e.texte=[...document.querySelectorAll(FIN)].map(d=>d.innerText).join(' ').replace(/\s+/g,' ').slice(0,200);await S(1500);await fermer()}catch(x){e.erreur=String(x)}return e};
'prêt'
