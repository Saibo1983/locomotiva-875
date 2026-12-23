# Locomotiva FS 875.110 in 3D (modellino H0, Ernesto Breda 2-6-0T)

Pagina unica `index.html`, WebGL1 grezzo, senza librerie. Pubblicata come artifact di Claude
("Locomotiva FS 875.110 in 3D", https://claude.ai/artifact/1ZwFNfXNJfjMutXsrgo1zX). Ultima versione pubblicata prima di spostare il lavoro qui: seq 220.
Lingua: scrivere SEMPRE in italiano all'utente.

## Regole dell'utente (rigide)
- Lavorare solo da disegni e foto. Non inventare: dire onestamente cosa e' stimato.
- Prima misurare e verificare sui disegni/foto, MOSTRARE il controllo, poi modificare. Niente pezzi o tubi "a caso".
- Fare solo cio' che viene chiesto. Non togliere altro, non "migliorare" per conto proprio. Se l'interpretazione e' incerta, dirlo.
- Non dire che un render conferma una cosa che non si vede davvero (attenzione ai render vecchi: rileggere il file prima di modificare).
- Il gancio e il corrimano posteriore del modellino sono giocattoli: ignorarli.
- Gli elementi meccanici sono semplici e SIMMETRICI (es. braghe a Y dei tubi sabbia: lato destro = specchio del sinistro).
- Dopo ogni modifica: `python3 tools/err.py` (deve stampare `[]`), render di controllo, poi pubblicare.

## Coordinate
- Modello specchiato con s=±1: z positivo = lato SINISTRO, z negativo = lato DESTRO. x negativo = davanti. y = quota.
- Due spazi: MESH (coordinate di costruzione) e MONDO (dopo `warp(p)`, che deforma). Gli helper `M`, `RR`, `GL`, `RW` sono deformati dentro `Mesh.v`; `CYB` e gli assi no.
  `inv(x,y,z)` (Newton) riporta un punto MONDO in coordinate mesh. I punti letti col tool "Nome" sono coordinate MONDO.
- BY=565 asse caldaia (mesh). Raggio caldaia mesh 114 (121 in camera a fumo), mondo ~108,3 (115).
- Assi accoppiati AX=[-184,195,686], raggio ruote RD=168.
- Helper principali: Mesh (box, cyl, prism, tube, ball, quad, tri, rivet, lathe, sweep), `prun(s,pts,r,c)` tubo con segno lato, `pipe`, `surf`, `clip`.

## Camera di prova
`CAM={eye,F,Rv,Uv,t,asp}`; variabili globali `yaw,pit,zoom,pan,dirty`. yaw=pi vede il lato destro (davanti a destra), yaw=0 il sinistro; zoom piu' grande = piu' lontano.
`tools/render.py out.png yaw pit zoom X Y` fa uno screenshot (Playwright + Chromium software).

## Strumenti nell'app
- "Nome": clic su un punto -> etichetta (righe `TAGI=TGN("...")` nel codice) + coordinate; l'utente le incolla in chat.
- "Nota": screenshot del canvas con marcatore rosso, "Retta: no/si" per tracciare linee dritte.

## Pubblicazione (se si lavora da Claude con Artifact)
Slug artifact 04993b67-661b-4ee8-b381-905fe90e8fc8, pubblico, titolo "Locomotiva FS 875.110 in 3D", file `index.html`.
Il secondo artifact "Gruppo di trasmissione FS 875" e' un altro modello (three.js): non toccarlo.

## Riferimenti (NON nel repo: troppo pesanti, ~750 MB)
Disegni (es. AR_01_01_02_0010_00_0004 ...) e foto del modellino: tenerli fuori dal repo; chiedere all'utente di allegarli.

## Ultimo stato del lavoro (23/12/2026)
- Sabbiera lato destro: asta orizzontale con leva a forcella dal perno in cima alla cassetta, 3 supporti equidistanti; collettori 1 neri attaccati al bordo del duomo; braghe a Y in ottone simmetriche; tubi neri che scendono sul bordo esterno della caldaia fino dietro la cassa acqua.
- Aperto: l'utente ha dato i punti x -248/-164, y 641, z 104 (mondo, lato sinistro) dove i tubi escono sotto la cassetta; non ancora usati.
- Altri punti aperti: flussi "Impianti" (vapore, fischio, sabbiera, aria), parafiamma, valvole blu, estremo interno dell'asta in cabina.
