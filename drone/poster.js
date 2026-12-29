// À exécuter dans l'onglet studio.youtube.com/channel/UCzF-O8yo8-nRlI1_bOJZPug (tableau de bord), en COLLANT ce code dans l'outil JavaScript du navigateur (la page refuse eval), puis pour chaque vidéo : 1) window.preparer(n) et attendre etat[n].etape = 'CLIQUER LE JOUR' ; 2) VRAI clic (outil computer) sur le jour, à etat[n].clic (déjà dans le repère de capture 1211x908 ; vérifier ce repère) : un clic simulé en JavaScript ne marche pas ; vérifier d'un coup d'œil ; 3) window.valider(n), qui met l'heure, contrôle tout et programme.
window.S = ms => new Promise(r => setTimeout(r, ms));
window.q = s => document.querySelector(s);
window.jusqua = async (f, ms, nom) => { const t = Date.now(); while (Date.now() - t < ms) { const v = f(); if (v) return v; await S(400); } throw new Error('délai dépassé : ' + nom); };
window.base = 'https://raw.githubusercontent.com/spotsdefrance/spotsdefrance.github.io/gus/';
window.FIN = 'ytcp-video-share-dialog,ytcp-uploads-still-processing-dialog';
window.fermer = async () => { const c = [...document.querySelectorAll(FIN)].flatMap(d => [...d.querySelectorAll('#close-button,#close-icon-button')]).find(x => x.offsetParent); if (c) { c.click(); await S(1800); } };
window.vis = s => [...document.querySelectorAll(s)].find(b => b.offsetParent);
window.MOIS = ['janv', 'févr', 'mars', 'avr', 'mai', 'juin', 'juil', 'août', 'sept', 'oct', 'nov', 'déc'];
window.etat = window.etat || {};
window.dater = async (e, v) => { // de « Détails » jusqu'au choix du jour
    for (let j = 0; j < 3; j++) { q('ytcp-uploads-dialog #next-button').click(); await S(1500); }
    if (!v.sortie) throw new Error('pas de date de sortie dans drone.json');
    const [jour, heure] = v.sortie.split(' '), [A, M, J] = jour.split('-').map(Number);
    if (new Date(jour + 'T' + heure) < new Date(Date.now() + 1800000)) throw new Error('date de sortie passée ou trop proche : ' + v.sortie);
    (await jusqua(() => vis('#second-container-expand-button'), 15000, 'bloc Programmer')).click(); await S(1500);
    (await jusqua(() => vis('#datepicker-trigger'), 10000, 'choix de la date')).click(); await S(1500);
    const jr = () => { const mo = [...document.querySelectorAll('ytcp-date-picker .calendar-month')].find(x => { const l = x.textContent.trim().toLowerCase(); return l.startsWith(MOIS[M - 1]) && l.slice(0, 14).includes(String(A)); }); return mo && [...mo.querySelectorAll('.calendar-day')].find(x => x.textContent.trim() === String(J)); };
    const d = await jusqua(jr, 60000, 'jour introuvable');
    d.scrollIntoView({ block: 'center' }); await S(700); const r = d.getBoundingClientRect();
    Object.assign(e, { etape: 'CLIQUER LE JOUR', sortie: v.sortie, heure, attendu: J + ' ' + MOIS[M - 1], annee: A, titre: v.titre, clic: [Math.round((r.x + r.width / 2) * 1211 / innerWidth), Math.round((r.y + r.height / 2) * 1211 / innerWidth)], fenetre: [innerWidth, innerHeight] });
};
// « jour introuvable » : onglet en arrière-plan, le calendrier s'affiche seulement après une capture d'écran. Faire la capture, cliquer le jour, remplir etat[n] à la main (etape, sortie, heure, attendu, annee, titre), puis valider(n).
// brouillon déjà envoyé (statut « brouillon » + youtube_id) : ouvrir sa fiche (« Modifier le brouillon »), reprendre(n), clic sur le jour, valider(n)
window.reprendre = async n => {
  const e = etat[n] = { etape: 'reprise' };
  try {
    const v = (await (await fetch(base + 'drone.json?' + Date.now())).json()).find(x => x.n === n), f = q('ytcp-uploads-dialog');
    if (v.statut !== 'brouillon' || !f.innerText.includes(v.youtube_id)) throw new Error('mauvaise fiche');
    if (!/Aucun problème/i.test(q('ytcp-uploads-dialog .progress-label').innerText)) throw new Error('vérifications pas finies');
    if (q('ytcp-uploads-dialog #title-textarea #textbox').innerText.trim() !== v.titre) throw new Error('titre');
    if (q('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').getAttribute('aria-checked') !== 'true') throw new Error('audience');
    await dater(e, v);
  } catch (x) { e.erreur = String(x); }
  return e;
};
window.preparer = async n => {
  const e = window.etat[n] = { etape: 'début' };
  try {
    if (!location.pathname.includes('UCzF-O8yo8-nRlI1_bOJZPug')) throw new Error('mauvaise chaîne');
    const v = (await (await fetch(base + 'drone.json?' + Date.now())).json()).find(x => x.n === n);
    if (!v || v.statut !== 'à publier') throw new Error('absente ou déjà publiée');
    if ([...document.querySelectorAll('ytcp-video-row')].some(r => r.innerText.includes(v.titre))) throw new Error('titre déjà présent');
    const titre = () => { const x = q('ytcp-uploads-dialog #title-textarea #textbox'); return x && x.offsetParent && x.innerText.trim() === 'drone ' + n && x; };
    if (!titre()) { // sinon : fiche déjà ouverte par un envoi lent, on la termine
      if (q('ytcp-uploads-dialog #title-textarea #textbox')?.offsetParent) throw new Error('une autre fiche est ouverte');
      const r = await fetch(base + 'drone/' + v.f + '.mp4'); if (!r.ok) throw new Error('fichier ' + r.status);
      const b = await r.blob(); await fermer();
      const u = vis('#upload-icon'); if (u) u.click(); else { vis('ytcp-button#create-icon, #create-icon, button[aria-label="Créer"]').click(); await S(1500); [...document.querySelectorAll('tp-yt-paper-item')].find(x => x.offsetParent && /mettre en ligne des vidéos|importer/i.test(x.innerText)).click(); } e.etape = 'envoi';
      const i = await jusqua(() => q('ytcp-uploads-file-picker input[type=file]'), 40000, 'fenêtre import'); await S(1200);
      const dt = new DataTransfer(); dt.items.add(new File([b], 'drone-' + n + '.mp4', { type: 'video/mp4' })); i.files = dt.files; i.dispatchEvent(new Event('change', { bubbles: true }));
    }
    const T = await jusqua(titre, 240000, 'fiche ou limite YouTube'); await S(1500);
    const De = q('ytcp-uploads-dialog #description-textarea #textbox');
    const put = (el, t) => { el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, t); };
    put(T, v.titre); await S(700); put(De, v.description); await S(700);
    const k = q('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]'); k.scrollIntoView(); k.click(); await S(700);
    e.lien = (await jusqua(() => [...document.querySelectorAll('ytcp-uploads-dialog a')].map(a => a.href).find(h => /\/shorts\/|youtu\.be\//.test(h)), 120000, 'lien'));
    if (T.innerText.trim() !== v.titre || !De.innerText.startsWith(v.description.slice(0, 20)) || k.getAttribute('aria-checked') !== 'true') throw new Error('fiche mal remplie : ' + T.innerText);
    document.activeElement.blur(); document.body.click(); await S(600);
    // attendre la fin des vérifications (10 min) : avant, YouTube affiche un avertissement au moment de programmer
    await jusqua(() => /Vérifications terminées/i.test(q('ytcp-uploads-dialog .progress-label')?.innerText || ''), 1500000, 'fin des vérifications'); e.controle = q('ytcp-uploads-dialog .progress-label').innerText.trim(); if (!/Aucun problème/i.test(e.controle)) throw new Error('vérification : ' + e.controle);
    await dater(e, v);
  } catch (x) { e.erreur = String(x); }
  return e;
};
window.valider = async n => {
  const e = window.etat[n];
  try {
    if (!e || e.etape !== 'CLIQUER LE JOUR') throw new Error('preparer() pas terminé');
    const i = vis('#time-of-day-container input'); i.focus(); i.select(); document.execCommand('insertText', false, e.heure); await S(500); i.dispatchEvent(new Event('change', { bubbles: true })); i.blur(); await S(1500);
    const D = vis('#datepicker-trigger').innerText.trim().toLowerCase(), H = vis('#time-of-day-container input').value;
    if (!D.startsWith(e.attendu) || !D.includes(String(e.annee)) || H !== e.heure) throw new Error('date ou heure fausse : ' + D + ' ' + H);
    if (!q('ytcp-uploads-dialog').innerText.includes('Programmer comme publique')) throw new Error('pas en mode programmé');
    e.bouton = q('ytcp-uploads-dialog #done-button').innerText.trim(); if (!/programmer/i.test(e.bouton)) throw new Error('bouton inattendu : ' + e.bouton);
    q('ytcp-uploads-dialog #done-button').click(); e.etape = 'programmation';
    await jusqua(() => [...document.querySelectorAll(FIN)].some(d => d.innerText.includes(e.titre.slice(0, 25))) || !vis('ytcp-uploads-dialog #done-button'), 120000, 'confirmation');
    e.etape = 'programmée'; await S(1500); await fermer();
  } catch (x) { e.erreur = String(x); }
  return e;
};
// enchaîner : valide a puis prépare b (moins de 50 s par appel)
window.suite = async (a, b) => { const x = await valider(a); if (x.erreur) return x; window.pr = b ? preparer(b) : null; const y = b && await Promise.race([pr, S(24000)]); return [x.etape, x.sortie, x.lien, y && [y.etape, y.sortie, y.clic, y.erreur]]; };
'prêt'
