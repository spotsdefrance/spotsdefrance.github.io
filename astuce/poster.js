// À exécuter dans l'onglet studio.youtube.com/channel/UCnQ27lIAhymJ3V9CQAto9Ig (tableau de bord), en COLLANT ce code dans l'outil JavaScript du navigateur (la page refuse eval), avec à la fin window.serie([n, n+1…]) ; suivre window.etat (environ 30 s par vidéo). S'arrête à la première erreur.
const S = ms => new Promise(r => setTimeout(r, ms));
const q = s => document.querySelector(s);
const jusqua = async (f, ms, nom) => { const t = Date.now(); while (Date.now() - t < ms) { const v = f(); if (v) return v; await S(400); } throw new Error('délai dépassé : ' + nom); };
const base = 'https://raw.githubusercontent.com/spotsdefrance/spotsdefrance.github.io/gus/astuce/';
const FIN = 'ytcp-video-share-dialog,ytcp-uploads-still-processing-dialog';
const fermer = async () => { const c = [...document.querySelectorAll(FIN)].flatMap(d => [...d.querySelectorAll('#close-button,#close-icon-button')]).find(x => x.offsetParent); if (c) { c.click(); await S(1800); } };
window.etat = window.etat || {};
window.poster = async n => {
  const e = window.etat[n] = { etape: 'début' };
  try {
    if (!location.pathname.includes('UCnQ27lIAhymJ3V9CQAto9Ig')) throw new Error('mauvaise chaîne');
    const v = (await (await fetch(base + 'file.json?' + Date.now())).json()).find(x => x.n === n);
    if (!v || v.statut !== 'à publier') throw new Error('absente ou déjà publiée');
    const titre = () => { const x = q('ytcp-uploads-dialog #title-textarea #textbox'); return x && x.offsetParent && x.innerText.trim() === 'astuce ' + n && x; };
    if (!titre()) { // sinon : fiche déjà ouverte par un envoi lent, on la termine
      if (q('ytcp-uploads-dialog #title-textarea #textbox')?.offsetParent) throw new Error('une autre fiche est ouverte');
      const r = await fetch(base + 'videos/' + String(n).padStart(2, '0') + '.mp4'); if (!r.ok) throw new Error('fichier ' + r.status);
      const b = await r.blob(); await fermer();
      q('#upload-icon').click(); e.etape = 'envoi';
      const i = await jusqua(() => q('ytcp-uploads-file-picker input[type=file]'), 40000, 'fenêtre import'); await S(1200);
      const dt = new DataTransfer(); dt.items.add(new File([b], 'astuce-' + n + '.mp4', { type: 'video/mp4' })); i.files = dt.files; i.dispatchEvent(new Event('change', { bubbles: true }));
    }
    const T = await jusqua(titre, 240000, 'fiche ou limite YouTube'); await S(1500);
    const De = q('ytcp-uploads-dialog #description-textarea #textbox');
    const put = (el, t) => { el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, t); };
    put(T, v.titre); await S(700); put(De, v.description); await S(700);
    const k = q('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); k.scrollIntoView(); k.click(); await S(700);
    e.lien = (await jusqua(() => [...document.querySelectorAll('ytcp-uploads-dialog a')].map(a => a.href).find(h => /\/shorts\/|youtu\.be\//.test(h)), 120000, 'lien'));
    if (T.innerText.trim() !== v.titre || !De.innerText.startsWith(v.description.slice(0, 20)) || k.getAttribute('aria-checked') !== 'true') throw new Error('fiche mal remplie : ' + T.innerText);
    document.activeElement.blur(); document.body.click(); await S(600);
    await jusqua(() => /termin|Traitement|Vérification|HD/i.test(q('ytcp-uploads-dialog .progress-label')?.innerText || ''), 240000, 'fin envoi');
    for (let j = 0; j < 3; j++) { q('ytcp-uploads-dialog #next-button').click(); await S(1500); }
    const p = await jusqua(() => q('tp-yt-paper-radio-button[name="PUBLIC"]'), 10000, 'visibilité'); p.click(); await S(1200);
    if (p.getAttribute('aria-checked') !== 'true') throw new Error('pas en public');
    q('ytcp-uploads-dialog #done-button').click(); e.etape = 'publication';
    await jusqua(() => [...document.querySelectorAll(FIN)].some(d => d.innerText.includes(v.titre.slice(0, 25))), 120000, 'confirmation');
    e.etape = 'publiée'; e.titre = v.titre; await S(1500); await fermer();
  } catch (x) { e.erreur = String(x); }
  return e;
};
window.serie = async L => { window.etat.fini = false; for (const n of L) { const e = await window.poster(n); if (e.erreur) break; } window.etat.fini = true; };
'prêt'
