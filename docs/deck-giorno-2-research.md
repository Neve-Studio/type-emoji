# Deck del giorno 2: pezzi + regole = infinite varianti

tipo: deep research
data: 2026-11-28

Workshop NABA "Type & Emoji", 3-4 dicembre 2026. Il giorno 2 lo tiene Simone Verduci: gli studenti
montano emoji a pezzi con un kit disegnato a partire da un carattere tipografico, nel generatore p5.js
di questo repository (l'Emoji Kit, https://neve-studio.github.io/type-emoji/, `sketch.js`), lo
modificano con l'AI (regole, colore, movimento) e alla fine stampano un libretto.

La deck c'è già, su neve-slides, con cadavre exquis, Mr. Potato Head, Queneau, Identikit, Beowolf,
Sol LeWitt, Processing/p5.js, Patt Vira e CryptoPunks. Il giorno 1 ha già coperto la storia delle
emoji (Kurita, Unicode, Fahlman, Harvey Ball, Susan Kare, Genmoji, Emoji Kitchen e il resto). Questa
pagina cerca tutto quello che manca, senza ripetere quei nomi.

Richiesto:

1. **Filone A**: storia e arte dei sistemi combinatori e modulari, 10-15 riferimenti.
2. **Filone B**: creative coding e design generativo di oggi, 10-15 riferimenti e 3-5 sketch p5.js
   con link verificato.
3. **Filone C**: programmare con l'AI per designer (citazioni verbatim solo da fonte primaria), più
   zine e specimen stampati per la slide del libretto.
4. **Video**: al massimo 25, orizzontali 16:9, con URL, durata, misure, lingua e un intervallo di
   30-90 secondi; anche making-of di emoji, Unicode, type design ripreso dal vero, il Würfelspiel di
   Mozart suonato, Vera Molnár.
5. Per ogni riferimento: perché c'entra, fonte primaria, immagine con licenza, video, sezione della
   deck e testo della slide in italiano.

Le sezioni della deck: **01** storia combinatoria, **02** lettere che si generano, **03** emoji che si
combinano, **04** il tool, **05** basi p5.js, **06** pomeriggio con l'AI e libretto.

Le etichette:

- **[aperto]**: ho aperto io la pagina e letto la frase o il dato.
- **[provato]**: l'ho eseguito o misurato (yt-dlp per i video, rendering in Edge per gli sketch,
  API di Commons per le licenze).
- **[non verificato]**: l'ho solo da una fonte secondaria, dalla memoria o da un risultato di
  ricerca.
- **[mia deduzione]**: un mio ragionamento, non una fonte.

## In breve

1. **La frase che regge tutta la giornata** è già nelle fonti: Knuth, 1982, "an infinite variety of
   related letters from the same specification" [aperto]. Messa accanto all'Emoji Kit dice agli
   studenti cosa stanno facendo meglio di qualunque slogan.
2. **Il riferimento più vicino all'Emoji Kit** non è un NFT: sono i *Changeable Gentlemen* di
   Ackermann (1818-19), carte a strisce testa/busto/gambe che promettono 21.952 ritratti. Subito dopo
   lo sketch "Object-Oriented Faces" di Jeff Thompson in p5.js: occhi e bocche in PNG, 320
   combinazioni, la stessa architettura di `sketch.js` [provato].
3. **Per il pomeriggio con l'AI** le fonti più forti sono tre e tutte primarie: la regola d'oro di
   Simon Willison ("non metto codice che non saprei spiegare"), la AI Usage Policy di p5.js stessa
   ("devi saper spiegare ogni riga") e ShiffBot di Dan Shiffman, un'AI che *non* ti dà la risposta.
   Ne escono sei regole per gli studenti, ognuna con la sua fonte (sezione 3.2).
4. **Il video migliore della giornata** è Angela Guzman e Raymond Sepulveda (CNBC, 2:30-3:40): la
   cacca di Apple copiata, incollata e ricolorata diventa il cono gelato. È la combinatoria detta da
   chi ha disegnato le prime emoji di Apple.
5. **Ventidue dei 25 video sono 1920x1080 o più** [provato]; tre sono a bassa risoluzione e sono
   segnati. Nessun video l'ho guardato: gli intervalli vengono da sottotitoli o capitoli, e vanno
   visti prima della lezione.
6. **Per il libretto stampato** le immagini sicure sono quelle in pubblico dominio o CC0 (Mozart,
   Chernoff, Llull, Kircher, Metafont). Le opere di Molnár, Nees, Nake, Albers, Aicher e Crouwel hanno
   diritti vivi anche quando la foto su Commons è libera: in slide si mostrano per citazione, nel
   libretto no senza chiedere [mia deduzione].

## 1. Filone A: storia e arte dei sistemi combinatori

In ordine di forza didattica. Ogni scheda: perché c'entra, fonte, immagine, video, sezione, slide.

### A1. Changeable Gentlemen, Rudolph Ackermann, 1818-19

- **Perché.** È l'Emoji Kit di due secoli fa: carte divise in tre strisce (testa, busto, gambe) che si
  rimescolano in una scatola. La promessa scritta sotto il coperchio è un numero, non un disegno.
- **Fonte.** V&A, O1123035 [aperto, API]: "Seventy eight interchaneable cards", in tre scomparti,
  1819. https://collections.vam.ac.uk/item/O1123035/changeable-gentlemen/ — Princeton Graphic Arts
  [aperto]: le istruzioni dichiarano "twenty-one thousand nine hundred and fifty-two different
  permutations"; Twyman data il primo "Changeable Gentleman" di Ackermann al 1818.
  https://graphicarts.princeton.edu/2020/01/09/21552-portraits-in-a-treen/
- **Attenzione ai numeri.** 21.952 è 28³, ma il set del V&A ha 78 carte, cioè 26 per striscia, cioè
  26³ = 17.576 [mia deduzione]. Il titolo della pagina di Princeton dice "21,552". In slide usate la
  cifra dichiarata dall'editore e ditelo: "promettevano 21.952 ritratti". Che le figure fossero 28 per
  striscia è [non verificato].
- **Immagine.** Foto V&A, solo uso non commerciale (termini V&A). Va bene in aula, non nel libretto.
- **Video.** Nessuno verificato.
- **Sezione.** 01, apertura.
- **Slide.** **21.952 signori in una scatola** — Ackermann, Londra, 1818. / Testa, busto, gambe:
  carte a strisce da rimescolare. / La promessa sul coperchio è un numero.

### A2. Musikalisches Würfelspiel, attribuito a Mozart, Simrock 1792

- **Perché.** 176 battute già scritte, due dadi e una tabella: il valzer lo "compone" chi tira.
  Pezzi + regola = musica che nessuno ha mai sentito, ed è la versione più chiara del Random
  dell'Emoji Kit.
- **Fonte.** https://en.wikipedia.org/wiki/Musikalisches_W%C3%BCrfelspiel [aperto]: K.516f,
  pubblicato da Simrock nel 1792, 2 × 11¹⁴ = 759.499.667.166.482 valzer; l'attribuzione a Mozart non
  è autenticata, e il genere esiste dal 1757 (Kirnberger).
- **Immagine.** `File:Musikalisches_Würfelspiel_Stadler.png`, pubblico dominio [provato, API
  Commons]. https://commons.wikimedia.org/wiki/File:Musikalisches_W%C3%BCrfelspiel_Stadler.png
- **Video.** Jean-François Zygel, "MOZART · JEU DE DÉS" (vedi lista video n. 2), 0:40-2:00: le 176
  battute, il tiro, la tabella; 6:00-7:30: 11 possibilità per battuta, servirebbero circa 480
  milioni di anni per suonarle tutte. In francese. Alternativa in inglese: WebPiano Academy
  https://www.youtube.com/watch?v=QUP3fnpdIYs, 1920x1080, 10:20, 6:00-7:11 "How to play the game"
  (dai capitoli).
- **Sezione.** 01.
- **Slide.** **Il valzer coi dadi** — 176 battute, due dadi, una tabella. / 759 mila miliardi di
  valzer possibili. / Il compositore scrive i pezzi, il caso li sceglie.

### A3. Chernoff faces, Herman Chernoff, 1973

- **Perché.** Un volto fatto di parti (occhi, bocca, naso, forma della testa) dove ogni parte porta
  un dato. È la prova che un kit di pezzi facciali è anche un linguaggio, non solo un gioco.
- **Fonte.** H. Chernoff, "The Use of Faces to Represent Points in k-Dimensional Space Graphically",
  JASA 68(342):361-368, 1973. https://doi.org/10.1080/01621459.1973.10482434 [aperto, solo la scheda:
  fino a 18 variabili; il programma è di Elizabeth Hinkley].
- **Immagine.** `File:Chernoff_faces_for_evaluations_of_US_judges.svg`, pubblico dominio [provato].
  https://commons.wikimedia.org/wiki/File:Chernoff_faces_for_evaluations_of_US_judges.svg
- **Video.** Patrick Kennelly, https://www.youtube.com/watch?v=WWfbwiO8NNs, 1920x1080, 3:22,
  inglese [provato]. 0:00-1:05, oppure 1:05-2:10 con la mappa di Los Angeles di Eugene Turner (bocca =
  disoccupazione, forma della testa = ricchezza). Dai sottotitoli.
- **Sezione.** 03 (o 01).
- **Slide.** **Facce che portano dati** — Chernoff, 1973. / Ogni pezzo del volto è un numero. / Le
  vostre emoji possono dire qualcosa, non solo sorridere.

### A4. Vera Molnár, *Interruptions*, 1968-69

- **Perché.** Una regola semplice (linee ruotate a caso in una griglia, alcune tolte) e una "macchina
  immaginaria" prima ancora del computer. Il "caso controllato" è esattamente il Random con le regole
  di `sketch.js`.
- **Fonte.** La fonte primaria di Molnár non l'ho aperta. Le sue parole vengono dai sottotitoli del
  video del Centre Pompidou [provato]: "using simple rules… series of motifs", "deliberate and
  controlled chance".
- **Immagine.** `File:Vera_Molnar._Interruptions_à_recouvrements_from_1969.jpg`, CC0 [provato]: la CC0
  copre la foto da Flickr, non l'opera (Molnár è morta nel 2023, i diritti sono vivi).
  https://commons.wikimedia.org/wiki/File:Vera_Molnar._Interruptions_%C3%A0_recouvrements_from_1969.jpg
- **Video.** Centre Pompidou, n. 6 della lista, 0:20-1:40. Per la sezione 02: Sotheby's, le sue
  lettere generate (n. 5). Lei che parla: n. 25.
- **Sezione.** 01, e 02 con le lettere.
- **Slide.** **Il caso, ma controllato** — Vera Molnár, 1968. / Una griglia, una regola, poche
  eccezioni. / Prima del computer usava una "macchina immaginaria".

### A5. Metafont, Donald Knuth, 1977-82

- **Perché.** Un carattere descritto da parametri, non disegnato lettera per lettera: cambi un numero
  e cambia tutta la famiglia. È il ponte tra "lettere" e "generatore".
- **Fonte.** D. Knuth, "The Concept of a Meta-Font", *Visible Language* 16(1), 1982 [aperto]:
  https://gwern.net/doc/design/typography/1982-knuth.pdf — "an infinite variety of related letters
  from the same specification"; 28 parametri più 3.
- **Immagine.** `File:Metafont-example-output.svg`, CC0 [provato].
  https://commons.wikimedia.org/wiki/File:Metafont-example-output.svg
- **Video.** "32 Years of Metafont", San Francisco Public Library (n. 4): 32:00-34:40, il font Punk
  disegnato in un giorno, con un generatore casuale che lo cambia a ogni stampa. Alternative: 13:30-14:45
  o 24:50-25:15. Dai sottotitoli.
- **Sezione.** 02.
- **Slide.** **Infinite lettere da una ricetta** — Knuth, 1982. / Un carattere scritto come
  parametri. / Cambi un numero, cambia tutta la famiglia.

### A6. LEGO, sei mattoncini 2×4, 1958

- **Perché.** Il numero che tutti capiscono: sei pezzi uguali fanno 915.103.765 combinazioni. Serve
  a far sentire quanto cresce in fretta un kit piccolo.
- **Fonte.** https://www.lego.com/en-us/history/articles/d-the-stud-and-tube-principle [aperto]:
  915.103.765; brevetto del 28 gennaio 1958.
- **Immagine.** `File:Lego_Color_Bricks.jpg`, CC BY-SA 2.0, Alan Chia [provato].
  https://commons.wikimedia.org/wiki/File:Lego_Color_Bricks.jpg
- **Video.** https://www.youtube.com/watch?v=VeenZhDFF5U, 3:50-4:20: sconsigliato, canale non
  ufficiale con voce sintetica. Meglio la sola immagine.
- **Sezione.** 01.
- **Slide.** **Sei mattoncini** — 915.103.765 modi di metterli insieme. / Un kit piccolo esplode in
  fretta. / Il vostro ha più di sei pezzi.

### A7. Josef Albers, Kombinationsschrift, circa 1928-31

- **Perché.** Un alfabeto costruito con dieci forme standard (quadrati, quarti di cerchio, cerchi).
  È il gemello tipografico del kit: pochi pezzi, tante lettere.
- **Fonte.** https://bauhauskooperation.de/wissen/das-bauhaus/werke/druck-und-reklame/kombinationsschrift
  [aperto]: "zehn Standard-Elemente".
- **Immagine.** `File:Aa_Albers_Three.svg`, pubblico dominio su Commons (ricostruzione di Richard
  Kegler) [provato]; cautela: Albers è morto nel 1976 e i diritti sono gestiti da VG Bild-Kunst.
- **Video.** Nessuno.
- **Sezione.** 02.
- **Slide.** **Dieci pezzi, un alfabeto** — Albers al Bauhaus. / Quadrato, quarto di cerchio,
  cerchio. / Le lettere si montano, non si disegnano.

### A8. Font variabili OpenType

- **Perché.** Il discendente commerciale di Metafont: due disegni agli estremi, e tutto quello che sta
  in mezzo lo calcola il computer. Ogni studente li usa già senza saperlo.
- **Fonte.** Specifica OpenType, "OpenType Font Variations Overview" [aperto]:
  https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview. La data 2016 non l'ho
  trovata nella pagina [non verificato].
- **Immagine.** `File:Recursive_font_cube.png`, OFL, Stephen Nixon [provato].
  https://commons.wikimedia.org/wiki/File:Recursive_font_cube.png
- **Video.** Laurence Penney a dotconferences (n. 15), 3:50-5:20. Alternativa: It's Nice That con
  Monotype, https://www.youtube.com/watch?v=ZRaR5hPywFM, 4:00-5:20, master agli estremi e
  interpolazione.
- **Sezione.** 02.
- **Slide.** **Lo spazio fra due lettere** — Disegni gli estremi. / Il computer riempie il mezzo. /
  Ogni punto del cubo è un carattere.

### A9. Georg Nees, *Schotter*, 1968-70

- **Perché.** Una colonna di quadrati che si scompone sempre di più scendendo: una regola sola, un
  parametro che cresce. Si capisce in un secondo.
- **Fonte.** V&A, O221321 [aperto]: https://collections.vam.ac.uk/item/O221321/schotter-print-nees-georg/
- **Immagine.** Solo la foto V&A, uso non commerciale.
- **Video.** https://www.youtube.com/watch?v=4xRRFz8uKsg, 1:42, tutto.
- **Sezione.** 01 (o 05, come primo esercizio di regole).
- **Slide.** **Più scendi, più si rompe** — Nees, 1968. / Un quadrato, una regola, un numero che
  cresce.

### A10. Frieder Nake, *Hommage à Paul Klee*, 1965

- **Perché.** Un quadro fatto di "quasi mille decisioni casuali" dentro regole precise: la
  differenza tra caso e regola detta da chi c'era.
- **Fonte.** V&A, O211685 [aperto]:
  https://collections.vam.ac.uk/item/O211685/hommage-a-paul-klee-13965-print-nake-frieder/
- **Immagine.** Foto V&A, uso non commerciale.
- **Video.** Studio International, https://www.youtube.com/watch?v=UGjB36RXWQ8, 1920x1080, 19:18
  [provato], 10:00-11:45 ("almost a thousand random decisions"), dai sottotitoli.
- **Sezione.** 01.
- **Slide.** **Mille decisioni a caso** — Nake, 1965. / Le regole le scrive l'artista. / Le scelte
  le fa la macchina.

### A11. Manfred Mohr, *Cubic Limit*, dal 1972

- **Perché.** Gli spigoli di un cubo usati come alfabeto: un pezzo geometrico che diventa segno.
  Collega il filone delle lettere a quello dei pezzi.
- **Fonte.** https://www.emohr.com/themes/linesAsAlphabet.html [aperto]: "The 12 edges of the cube
  are used as an alphabet".
- **Immagine.** `File:Manfred_Mohr_P021G.jpg`, CC BY-SA 4.0, Manfred Mohr [provato].
  https://commons.wikimedia.org/wiki/File:Manfred_Mohr_P021G.jpg
- **Video.** ZKM, https://www.youtube.com/watch?v=lfdMnFvXBwc, intervallo non verificato.
- **Sezione.** 02.
- **Slide.** **Un cubo come alfabeto** — Mohr, 1972. / Dodici spigoli, dodici lettere. / Togline
  alcuni e ottieni un segno nuovo.

### A12. Athanasius Kircher, *Arca musarithmica*, 1650

- **Perché.** Una cassetta di listelli con frammenti musicali che chiunque combina per comporre:
  l'antenato barocco del Würfelspiel, ed è un oggetto, come il kit.
- **Fonte.** https://www.arca1650.info/about.html [aperto].
- **Immagine.** `File:Kircher-ark.jpg`, pubblico dominio [provato].
  https://commons.wikimedia.org/wiki/File:Kircher-ark.jpg
- **Video.** Levi McClain, https://www.youtube.com/watch?v=ko3kZr5N61I, 3840x2160, 23:25 [provato],
  13:53-15:18 dai capitoli.
- **Sezione.** 01.
- **Slide.** **Una cassetta che compone** — Kircher, 1650. / Listelli di musica da combinare. /
  Anche chi non sa scrivere musica ne esce con un inno.

### A13. Ramon Llull, *Ars magna*, circa 1305

- **Perché.** Dischi concentrici con lettere che, girati, generano tutte le combinazioni di concetti.
  È la prima "macchina combinatoria" che si cita: utile come origine, meno come esempio visivo.
- **Fonte.** Stanford Encyclopedia of Philosophy [aperto]: https://plato.stanford.edu/entries/llull/
- **Immagine.** `File:Ramon_Llull_-_Ars_Magna_Fig_1.png`, pubblico dominio [provato].
  https://commons.wikimedia.org/wiki/File:Ramon_Llull_-_Ars_Magna_Fig_1.png
- **Video.** ZKM, https://www.youtube.com/watch?v=fK-ovO_1j8I, in tedesco, intervallo non
  verificato.
- **Sezione.** 01, prima slide della genealogia.
- **Slide.** **Ruote di lettere** — Llull, 1305. / Giri i dischi, escono tutte le combinazioni. /
  Settecento anni prima del Random.

### A14. Scott McCloud, *Understanding Comics*, 1993

- **Perché.** Più un volto è semplice, più ci riconosciamo dentro: spiega perché un'emoji fatta di
  pochi pezzi funziona meglio di un ritratto.
- **Fonte.** Il libro (non aperto). Il TED talk lo dice a voce.
- **Immagine.** Nessuna libera.
- **Video.** TED, https://www.youtube.com/watch?v=fXYckRgsdjI, **320x240** [provato], 17:40,
  7:22-9:27. Il contenuto è giusto, la risoluzione no: meglio un fermo immagine.
- **Sezione.** 03.
- **Slide.** **Meno dettagli, più te** — McCloud, 1993. / Un cerchio, due punti e una linea: ci vedi
  te stesso.

### A15. Bruno Munari

- **Perché.** Il metodo prima della forma, e la semplicità come cosa difficile. Per una classe NABA
  è l'unico in casa: c'è un'intervista sul canale ufficiale della scuola.
- **Fonte.** La citazione da "Disegnare un albero" (1978) che circola non l'ho trovata nella fonte
  [non verificato, vedi 1.1]. Usate la sua voce nel video.
- **Immagine.** `File:Bruno_Munari_1950_foto_Federico_Patellani.jpg` su Commons; licenza non
  controllata [non verificato].
- **Video.** NABA, https://www.youtube.com/watch?v=nZdwVKmZBmw, 1920x1080, 1:33, italiano [provato],
  tutto ("un oggetto che più semplice di così non si possa fare"). RSI Archivi
  https://www.youtube.com/watch?v=OshJ-h3Lj9Q, 4:3 dentro 1440x1080, il fiasco come forma logica.
- **Sezione.** 01 o 06.
- **Slide.** **Semplificare è difficile** — Munari, nell'intervista della NABA. / Togliere fino a
  quando non si può togliere più niente.

### 1.1 Altri sette, più deboli o più di nicchia

Trovati da un secondo giro. Le citazioni di Perec, Mii e Calvino le ho ritrovate io nella pagina
originale [aperto]; il resto è [aperto dall'agente]. Video rimisurati da me con yt-dlp [provato],
tranne quello di Perec (YouTube mi ha chiesto il login: misure dell'agente); intervalli dai
sottotitoli automatici.

**A16. *Flip Flap*, Axel Scheffler, Nosy Crow, dal 2013.** Pagine tagliate a metà: ogni testa va su
ogni coda. È il kit a livelli in forma di libro per bambini. Nosy Crow: "121 possible combinations"
(https://nosycrow.com/blog/introducing-axel-schefflers-flip-flap-pets/; a me risponde 403, l'ha letto
l'agente). Nessuna immagine libera. Video: https://www.youtube.com/watch?v=GHSEIi0yWxQ, Nosy Crow,
1920x1080, 0:38, ma è l'anteprima dell'app, non del libro. Sezione 03. **Slide: Due metà, 121
animali** — Ogni testa su ogni coda: il libro è un generatore. / Il vostro kit fa lo stesso, un
livello per cartella.

**A17. Georges Perec, *La Vie mode d'emploi*, 1978.** Un palazzo di 10×10 stanze, i capitoli in
ordine col percorso del cavallo, e un "bi-carré latin orthogonal d'ordre 10" che distribuisce 42
liste di elementi obbligatori in ogni capitolo (BnF, https://classes.bnf.fr/ecrirelaville/album/perec/textes.xml
[aperto]). Liste di pezzi più una regola che non ripete mai la stessa coppia: più vicino al kit
dell'S+7. Immagine: `File:Cavalier_Euler_Tour10x10.svg`, CC BY-SA 4.0, Theon (è un percorso di Euler,
non quello di Perec: va scritto in didascalia). Video: Le Déca Littéraire,
https://www.youtube.com/watch?v=aQgunpdKBgA, 1280x720, 10:21, francese, 6:31-7:43. Sezione 01.
**Slide: Un romanzo col regolamento** — 100 stanze, 42 liste di 10 cose. / Ogni capitolo pesca dalle
liste con una regola.

**A18. Mii, Nintendo, 2006, e Memoji, Apple, 2018.** Il volto come menu di parti. Iwata Asks
(https://iwataasks.nintendo.com/interviews/wii/wii_channels/0/3/ [aperto]): "Making up a face just by
selecting different parts is an easy way to do it" e Nogami, "We also removed a lot of facial parts
as we were trying to be careful not to put in too many options". Apple Newsroom 2018: Memoji "by
choosing from a set of inclusive and diverse characteristics". Nessuna immagine libera (marchi
Nintendo e Apple). Video: promo Wii 2006 ricaricato, https://www.youtube.com/watch?v=mRz_dNtNk6Q,
1280x720, 0:25. Sezione 03. **Slide: Una faccia è un menu** — Nintendo ha tolto pezzi apposta. /
Troppe opzioni bloccano chi sceglie.

**A19. Dick Bruna, Miffy, dal 1955.** Due punti e una croce, una palette chiusa (mai il viola), forme
ritagliate e rifatte in un altro colore se non vanno (https://www.miffy.com/special-colours). Nessuna
immagine libera (Mercis bv). Video: "Dutch Profiles: Dick Bruna", https://www.youtube.com/watch?v=oiUu6kLGVMA,
1280x720, 3:40, olandese con voce inglese, 1:08-1:45. Sezione 03. **Slide: Due punti e una croce** —
Sposti la croce di niente e cambia l'umore.

**A20. Italo Calvino, *Il castello dei destini incrociati*, FMR 1969, Einaudi 1973.** Viaggiatori muti
che raccontano mettendo in fila i tarocchi viscontei, miniati per i duchi di Milano. Dalla Nota del
1973: "L'idea di adoperare i tarocchi come una macchina narrativa combinatoria mi è venuta da Paolo
Fabbri" (https://www.paolofabbri.it/recensioni-e-commenti/lettere_calvino_fabbri/ [aperto]).
Immagine: `File:Bembo-Visconti-tarot-arcanum-01-magician.jpg`, pubblico dominio. Video: booktuber,
https://www.youtube.com/watch?v=NLB8kUPT_2c, 1920x1080, 9:54, italiano, 1:32-2:31 (a 8:22 c'è una
parolaccia). Sezione 01. **Slide: Una macchina narrativa combinatoria** — Calvino, con i tarocchi
nati a Milano. / Stesse carte, ordine diverso, storia diversa.

**A21. Herbert Bayer, *Universal*, 1925.** Solo minuscole, "pure geometric forms that could be drawn
with ruler and compass" (Letterform Archive, https://letterformarchive.org/news/bauhaus-typefaces-part-two/).
Immagine: `File:Universal-Schrift_von_Herbert_Bayer.png`, pubblico dominio (ricostruzione). Video
solo studentesco (pofnfj3B4I4). Sezione 02, accanto ad Albers. **Slide: Un alfabeto col compasso** —
Cerchi e rette, nient'altro.

**A22. Karel Martens, monoprint, dal 1990 circa.** Stampa a mano con pezzi di metallo trovati su
cartellini d'archivio: gli stessi oggetti girati e ripetuti
(https://wilfriedlentz.com/work/untitled-monoprints-1990-2019/). Nessuna immagine libera delle
monoprint. Video: "Small Prints by Karel Martens", https://www.youtube.com/watch?v=qK5kAC4kAEg,
1920x1080, 1:31, tutto. Sezione 06, ponte verso il libretto. **Slide: Gli stessi pezzi, ogni giorno**
— Rottami di metallo, una stampa al giorno.

Scartato: Kyle McDonald, *Face Substitution* (2011): scambia volti interi, non combina pezzi.

Munari, verifica della citazione: la frase che circola è "il ramo che segue è sempre più sottile del
ramo che lo precede", da *Disegnare un albero*. L'agente l'ha trovata identica solo in un testo
firmato "Bruno Munari, Padova 1985" riportato in un libro del 2021 (fonte secondaria), con varianti
altrove; la pagina di Corraini risponde 429. Resta [non verificato]: o si cita "dal testo di Munari,
Padova 1985", o si controlla su una copia del libro.

## 2. Filone B: creative coding e design generativo di oggi

### B1. MIT Media Lab identity, E Roon Kang e Richard The, 2011

- **Perché.** Un logo che è un sistema: tre "spot" su una griglia, un algoritmo che genera un logo
  diverso per ogni persona del Lab. È l'Emoji Kit applicato a un'identità.
- **Fonte.** https://eroonkang.com/feature/mit-media-lab-identity [aperto]: "over 40,000
  permutations".
- **Immagine.** `File:MIT Media Lab logo.svg` su Commons, licenza non controllata [non verificato].
- **Video.** https://vimeo.com/20488585, 71 s; misure solo da oEmbed, Vimeo chiede il login a yt-dlp.
- **Sezione.** 04.
- **Slide.** **Un logo per ognuno** — MIT Media Lab, 2011. / Tre forme, una griglia, 40.000
  varianti. / Il marchio è il sistema, non il disegno.

### B2. Object-Oriented Faces, Jeff Thompson (sketch p5.js)

- **Perché.** La stessa architettura di `sketch.js`: occhi e bocche come PNG in cartelle, una classe
  `Face` che li pesca a caso. Si apre nell'editor e si legge in cinque minuti.
- **Fonte.** https://editor.p5js.org/jeffThompson/sketches/usFUuNak1 [provato: API dell'editor, file
  `sketch.js`, `face.js`, cartelle `eyes/` e `mouths/`; rendering in Edge]. 8 occhi × 8 × 5 bocche =
  320 combinazioni [mia deduzione dal conteggio dei file].
- **Immagine.** Screenshot mio, nella cartella del content (`01-sketch-jeff-thompson-object-oriented-faces.png`).
  Licenza dello sketch non dichiarata.
- **Sezione.** 04 o 05, demo dal vivo.
- **Slide.** **Lo stesso trucco, in 40 righe** — Una cartella di occhi, una di bocche. / Un `random()`
  per ognuna.

### B3. Golan Levin, Alphabet Synthesis Machine, 2001, e "Variable Faces", 2014

- **Perché.** Un programma che inventa sistemi di scrittura, e un compito da corso (CMU) che chiede
  esattamente un generatore di facce parametrico. È la consegna del giorno 2, fatta da altri.
- **Fonte.** http://www.flong.com/archive/projects/alphabet/index.html [aperto]: "more than 20,000
  abstract writing systems". Compito: https://ems.andrew.cmu.edu/2014a/assignments/assignment-04
  [aperto].
- **Immagine.** `File:Golan levin.jpg`, CC BY 2.0 [provato] (ritratto, non l'opera).
- **Video.** TED, https://www.youtube.com/watch?v=1G0MzlfMPuM, **850x480**, 15:33 [provato],
  3:20-4:45 (maluma/takete).
- **Sezione.** 02.
- **Slide.** **Una macchina che inventa alfabeti** — Levin, 2001. / Più di 20.000 scritture che
  nessuno ha mai usato.

### B4. Allison Parrish, *Computational Approaches to Typography*

- **Perché.** Un corso intero su lettere generate dal codice, con sketch p5.js aperti. Gli sketch
  asemici (lettere ibride, lettere su griglia) sono il ponte fra sezione 02 e 05.
- **Fonte.** http://comptypo.decontextualize.com/ [aperto]. Sketch:
  https://editor.p5js.org/allison.parrish/sketches/r1mIgSInQ e
  https://editor.p5js.org/allison.parrish/sketches/HJ8SCNHn7 [provato, rendering in Edge].
- **Immagine.** Screenshot miei (`02-…char74k-asemic.png`, `03-…asemic-griglia-3x3.png`).
- **Video.** https://vimeo.com/134734729 e https://www.youtube.com/watch?v=B4GR6JILVq4, intervalli
  non verificati.
- **Sezione.** 02 o 05.
- **Slide.** **Lettere che nessuno ha disegnato** — Una griglia 3×3, qualche linea a caso. /
  Sembrano una scrittura. Non lo sono.

### B5. Zach Lieberman

- **Perché.** Il creative coder più visibile di oggi, che parla di "sistemi" e di disegno ogni giorno.
  Il talk a Config 2026 (Figma) è recente e si capisce.
- **Fonte.** Talk "Developing creative systems", Figma Config 2026.
- **Immagine.** `File:Zachary Lieberman.jpg` su Commons, licenza non ricontrollata [non verificato].
- **Video.** https://www.youtube.com/watch?v=CaF0t8QrQjE, 1920x1080, 19:22 [provato], 3:30-4:45.
  Corto: *Más que la Cara*, https://www.youtube.com/watch?v=Nd_RvTp17OU, 1920x1080, 1:58 [provato],
  0:52-1:12.
- **Sezione.** 04 o 05.
- **Slide.** **Costruire sistemi, non immagini** — Lieberman. / Il tuo lavoro è la regola. / Le
  immagini vengono dopo.

### B6. Multiavatar, Gie Katon

- **Perché.** Un generatore di avatar a sei parti (fondo, faccia, occhi, bocca, capelli, top) con 48
  varianti ciascuna: il conto si fa in classe.
- **Fonte.** https://github.com/multiavatar/Multiavatar [aperto]. 48⁶ = 12.230.590.464 [mia deduzione];
  il README dice "less than 12 billion". Licenza propria (Multiavatar License).
- **Sezione.** 03 o 04.
- **Slide.** **48 alla sesta** — Sei pezzi, 48 scelte per pezzo. / Dodici miliardi di facce.

### B7. Open Peeps (Pablo Stanley, CC0) e Avataaars

- **Perché.** Kit di persone disegnate a mano e scomposte (teste, corpi, espressioni) in CC0: si
  possono rimontare e stampare senza chiedere niente a nessuno.
- **Fonte.** https://www.openpeeps.com/ [aperto]: CC0; "over 584,688" combinazioni (non ricalcolato).
  Avataaars: https://github.com/fangpenlin/avataaars-generator [aperto]; avataaars.com non aperto.
- **Sezione.** 03.
- **Slide.** **Un kit da regalare** — Teste, corpi, facce: tutto CC0. / Chiunque lo rimonta.

### B8. DiceBear e Boring Avatars

- **Perché.** Il kit di avatar come servizio: dai un nome, esce una faccia sempre uguale per quel nome.
  È il passo dopo il Random: la regola deterministica.
- **Fonte.** https://www.dicebear.com/ [aperto]: 63 stili, 44 in CC0. https://boringavatars.com/
  [aperto], MIT.
- **Sezione.** 04.
- **Slide.** **Lo stesso nome, la stessa faccia** — Il caso diventa una firma.

### B9. GitHub identicons, Jason Long, 2013

- **Perché.** Una griglia 5×5 simmetrica riempita da un hash: la faccia più semplice del mondo, fatta
  solo di regole.
- **Fonte.** https://github.blog/2013-08-14-identicons/ [aperto].
- **Immagine.** `File:Identicon.svg`, CC BY-SA 3.0 [provato]; è un identicon generico, non quello di
  GitHub.
- **Sezione.** 04.
- **Slide.** **Cinque per cinque** — Un numero diventa una figura. / Metà a caso, metà allo specchio.

### B10. Casa da Música, Sagmeister & Walsh con Ralph Ammer, 2007

- **Perché.** Un edificio come forma fissa, colori presi da un'immagine qualsiasi: un logo che si
  ricolora all'infinito. È la parte "colore" delle modifiche con l'AI.
- **Fonte.** https://vimeo.com/17353965, 161 s [aperto]; le "17 sfaccettature" non le ho verificate.
- **Sezione.** 04 o 06.
- **Slide.** **Una forma, mille colori** — Casa da Música, 2007. / La forma resta. Il colore lo
  sceglie una regola.

### B11. Visit Nordkyn, Neue, 2010

- **Perché.** Un logo che cambia col vento e la temperatura: la regola prende i dati dal mondo.
- **Fonte.** https://neue.no/work/visit-nordkyn/ [aperto]: "90 logos over 90 days". Video
  https://vimeo.com/108765350. Il "ogni 5 minuti" che si legge in giro non l'ho verificato.
- **Sezione.** 04.
- **Slide.** **Un logo che sente il vento** — Neue, 2010. / La regola prende i dati dal meteo.

### B12. Decovar, David Berlow, 2017

- **Perché.** Un font variabile decorativo a 15 assi: ornamenti e terminali come pezzi che si
  accendono e spengono. È l'Emoji Kit dentro una lettera.
- **Fonte.** https://github.com/googlefonts/decovar [aperto]. Licenza non ricontrollata.
- **Immagine.** https://raw.githubusercontent.com/TypeNetwork/fb-Decovar/master/documentation/decovar-samples.png
  (dal repository; licenza non ricontrollata).
- **Sezione.** 02.
- **Slide.** **Quindici manopole** — Decovar, 2017. / Ogni asse accende un pezzo della lettera.

### B13. GridFont, Anders Hoff (inconvergent)

- **Perché.** Lettere fatte di segmenti su una griglia, descritte come percorsi: una lettera è una
  lista di pezzi. Golan Levin ne ha fatto uno sketch p5.js.
- **Fonte.** https://github.com/inconvergent/gridfont [aperto], MIT.
  Sketch: https://editor.p5js.org/golan/sketches/EGWs_gTbR [provato, rendering in Edge].
- **Immagine.** Screenshot mio (`04-sketch-golan-levin-gridfont.png`).
- **Sezione.** 02 o 05.
- **Slide.** **Lettere come percorsi** — Una griglia, qualche segmento. / La lettera è una lista di
  istruzioni.

### B14. p5.js, Lauren Lee McCarthy, e *Generative Design*

- **Perché.** Chi ha fatto lo strumento che usano, e il manuale di riferimento con tutti gli esempi in
  p5.js. Per la sezione 05.
- **Fonte.** https://github.com/generative-design/Code-Package-p5.js [aperto], Apache 2.0.
- **Immagine.** `File:Lauren Lee McCarthy.jpg`, CC BY-SA 4.0 [provato].
- **Video.** Mozilla, https://www.youtube.com/watch?v=uA7xal-OxEc, 2:12, 0:00-0:45; e
  https://www.youtube.com/watch?v=i0hsQIajxb0, 7:55, 0:31-2:24.
- **Sezione.** 05.
- **Slide.** **Uno strumento per chi non programma** — p5.js nasce per artisti e designer. /
  Sbagliare è previsto.

### B15. Tim Rodenbröker e Genuary

- **Perché.** Rodenbröker insegna creative coding a designer grafici, con poster e tipografia.
  Genuary è il calendario di gennaio con un prompt al giorno; due prompt sono il giorno 2 in piccolo.
- **Fonte.** https://genuary2021.github.io/prompts [aperto]: giorno 25 "Make a grid of permutations of
  something", giorno 7 "Generate some rules, then follow them by hand on paper".
- **Video.** Rodenbröker, https://www.youtube.com/watch?v=SKDhkB8g1So, 1920x1080, 16:52 [provato],
  6:47-8:00 dai capitoli; teaser https://www.youtube.com/watch?v=QZPMfbBd-fM, 49 s.
- **Sezione.** 05 o 06.
- **Slide.** **"Una griglia di permutazioni di qualcosa"** — Genuary, giorno 25. / È il compito di
  oggi.

### 2.1 Gli sketch per la demo dal vivo

Tutti aperti nell'editor di p5.js e renderizzati in Edge [provato]. Le licenze non sono dichiarate:
si mostrano, non si copiano nel kit.

1. **Object-Oriented Faces**, Jeff Thompson — https://editor.p5js.org/jeffThompson/sketches/usFUuNak1
   — il più vicino al tool: cartelle di PNG e una classe `Face`.
2. **GridFont**, Golan Levin — https://editor.p5js.org/golan/sketches/EGWs_gTbR — lettere come
   segmenti su griglia.
3. **Asemic 3×3**, Allison Parrish — https://editor.p5js.org/allison.parrish/sketches/HJ8SCNHn7 —
   lettere inventate da poche regole.
4. **Char74k asemic**, Allison Parrish — https://editor.p5js.org/allison.parrish/sketches/r1mIgSInQ —
   lettere ibride da un dataset.
5. **10PRINT** in p5.js, dalla Coding Challenge #76 (video n. 13): da rifare dal vivo in 10 righe.

Di riserva, aperti solo via API: https://editor.p5js.org/jonosandilands/sketches/VA1cPllXO,
https://editor.p5js.org/23brownm/sketches/NZ3FutYCA, https://editor.p5js.org/madebyemily/sketches/da_cNu-Qs.
OpenProcessing non l'ho potuto aprire (429 e Cloudflare).

## 3. Filone C: programmare con l'AI, e il libretto

### 3.1 Programmare con l'AI

Tutte le citazioni qui sotto le ho ricontrollate io, parola per parola, nella pagina originale
[aperto], salvo dove è detto.

**C1. "Vibe coding", Andrej Karpathy, 2 febbraio 2025**

- **Perché.** Il controesempio: un programmatore bravissimo che descrive come si lavora senza leggere
  il codice, e lo riserva ai progetti da buttare.
- **Fonte.** https://x.com/karpathy/status/1886192184808149383 (prima frase, dall'oEmbed ufficiale):
  "There's a new kind of coding I call "vibe coding", where you fully give in to the vibes, embrace
  exponentials, and forget that the code even exists." Il resto del tweet ("I "Accept All" always",
  "throwaway weekend projects") l'ho letto solo da un mirror e da Willison che lo cita [non verificato
  nella fonte].
- **Video.** "Software Is Changing (Again)", Y Combinator, https://www.youtube.com/watch?v=LCEmiRjPEtQ,
  1920x1080, 39:31 [provato], 29:06-30:30 dal capitolo "Vibe Coding: Everyone is now a programmer".
- **Sezione.** 06.
- **Slide.** **Il vibe coding** — «Dimenticarsi che il codice esiste.» / Va bene per i giochi del
  weekend. / Non per un lavoro da consegnare.

**C2. La regola d'oro, Simon Willison, 19 marzo 2025**

- **Fonte.** https://simonwillison.net/2025/Mar/19/vibe-coding/ — "My golden rule for
  production-quality AI-assisted programming is that I won't commit any code to my repository if I
  couldn't explain exactly what it does to somebody else." E: "When I talk about vibe coding I mean
  building software with an LLM without reviewing the code it writes."
- **Perché.** Separa "usare l'AI" da "non leggere quello che fa". Si ricorda.
- **Sezione.** 06.
- **Slide.** **La regola d'oro** — Se non sai spiegarlo a un compagno, non tenerlo. / L'AI scrive, tu
  rispondi di quello che c'è.

**C3. p5.js, AI Usage Policy, 2025**

- **Fonte.** https://github.com/processing/p5.js/blob/main/AI_USAGE_POLICY.md — "LLMs often provide
  incorrect or incomplete answers, and they may create a false sense of understanding."; "Understand
  fully: You must be able to explain every line of code you submit"; "learning to code and
  contributing to open source are deeply human endeavors that requires curiosity, slowness, and
  community." Chiede di usare l'AI "assistively (like a reference or tutor) and not generatively".
- **Perché.** È la regola della libreria che usano. Detta da loro pesa più di qualunque docente.
- **Immagine.** Screenshot mio, `05-p5js-ai-usage-policy.png`.
- **Sezione.** 05 o 06.
- **Slide.** **Anche p5.js lo dice** — L'AI come tutor, non come autore. / Devi saper spiegare ogni
  riga. / Curiosità, lentezza, comunità.

**C4. ShiffBot, Dan Shiffman, gennaio 2024**

- **Fonte.** Pagina NYU ITP, https://tisch.nyu.edu/itp/news/spring-2024/exploring-the-future-of-learning--google-lab-sessions-with-dan-s.html
  [aperto dall'agente, non da me]; descrizione del video: "ShiffBot, an AI tool that helps you learn to
  code in p5.js without just giving you the answers."
- **Perché.** Il maestro di p5.js ha fatto un'AI che non scrive al posto tuo. È il modo d'uso da
  chiedere agli studenti.
- **Video.** Google Lab Sessions, https://www.youtube.com/watch?v=FBFcNPa36m8, 1920x1080, 4:08
  [provato], 1:50-3:05 (dai sottotitoli automatici).
- **Sezione.** 05 o 06.
- **Slide.** **Un tutor, non una scorciatoia** — Chiedi all'AI di spiegarti, non di fare al posto
  tuo.

**C5. Verificare, Simon Willison, marzo 2025**

- **Fonte.** https://simonwillison.net/2025/Mar/11/using-llms-for-code/ — "If you haven't seen it
  run, it's not a working system." e "a bad initial result isn't a failure, it's a starting point
  for pushing the model in the direction of the thing you actually want." Da
  https://simonwillison.net/2025/Mar/2/hallucinations-in-code/ [aperto dall'agente]: "Proving to
  yourself that the code works is your job."
- **Sezione.** 06.
- **Slide.** **Se non l'hai visto girare, non funziona** — Ogni modifica: salva, esegui, guarda. / Il
  primo tentativo è un punto di partenza.

**C6. Anthropic, "Best practices for Claude Code"**

- **Fonte.** https://code.claude.com/docs/en/best-practices — "If you've corrected the same thing
  twice and it's still wrong, a third correction mostly adds to a conversation that already contains
  two failed attempts"; e (letto dall'agente) "If you name the file, describe the symptom, and say what
  "fixed" looks like up front, you usually save yourself a round of corrections later." e "paste the
  screenshot of the design or the error into the prompt."
- **Perché.** Istruzioni pratiche di chi fa uno degli strumenti: come chiedere, quando ricominciare.
- **Sezione.** 06.
- **Slide.** **Chiedi come un art director** — Cosa, dove, come deve venire. / Allega lo screenshot.
  / Due correzioni fallite: ricomincia.

**C7. Stack Overflow Developer Survey 2025**

- **Fonte.** https://survey.stackoverflow.co/2025/ai — "The biggest single frustration, cited by 66%
  of developers, is dealing with "AI solutions that are almost right, but not quite,""; fiducia 33%,
  sfiducia 46%, "highly trusting" 3% (letto dall'agente). A supporto: Spracklen et al., arXiv
  2406.10279, pacchetti inventati "at least 5.2% for commercial models and 21.7% for open-source
  models" (letto dall'agente).
- **Sezione.** 06.
- **Slide.** **"Quasi giusto" è il problema** — Il 66% dei programmatori lo mette al primo posto. /
  L'AI inventa anche nomi che non esistono.

**C8. METR, luglio 2025**

- **Fonte.** https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ — "developers
  expected AI to speed them up by 24%, and even after experiencing the slowdown, they still believed AI
  had sped them up by 20%." Oggi la pagina dice che i risultati sono superati; l'aggiornamento del 24
  febbraio 2026 (https://metr.org/blog/2026-02-24-uplift-update/) dice che nel 2026 probabilmente sono
  più veloci, con dati deboli.
- **Uso.** Solo come curiosità sullo scarto fra la velocità percepita e quella vera, non come numero
  attuale.
- **Sezione.** 06, facoltativa.

**Le sei regole per gli studenti** (una slide, sezione 06):

1. **Leggi quello che incolli e sappilo spiegare.** Willison, regola d'oro; p5.js, "Understand fully".
2. **Ogni modifica: salva, esegui, guarda.** Willison, "If you haven't seen it run…".
3. **Una richiesta precisa alla volta: cosa vedi, cosa vuoi, dove** (per l'Emoji Kit: "nel blocco
   REGOLE di `sketch.js`…"). Anthropic, "name the file, describe the symptom…".
4. **Incolla l'errore esatto o lo screenshot, e chiedi di spiegarlo.** Anthropic; p5.js, "Help you
   understand error messages".
5. **Tieni una copia che funziona; dopo due correzioni fallite, ricomincia.** Anthropic, "corrected
   the same thing twice…".
6. **Diffida del "quasi giusto".** Stack Overflow 2025; p5.js, "false sense of understanding".

La regola 3 si appoggia bene su `sketch.js`, che ha già i blocchi `===== COLORI =====`,
`===== REGOLE =====` e `===== ANIMAZIONI =====`: dire all'AI in quale blocco lavorare è la richiesta
precisa [mia deduzione].

### 3.2 Il libretto: zine, specimen e libri di pittogrammi

**L1. *Emoji Dick*, Fred Benenson, 2009-10**

- **Perché.** *Moby Dick* tradotto frase per frase in emoji da più di 800 persone, poi stampato e
  rilegato. È il libro di emoji per eccellenza.
- **Fonte.** https://web.archive.org/web/20250102102215/https://www.emojidick.com/ [aperto
  dall'agente]: "a crowd sourced and crowd funded translation of Herman Melville's Moby Dick into
  Japanese emoticons called emoji", circa 10.000 frasi.
- **Immagine.** Nessuna libera del libro.
- **Video.** IgniteNYC, https://www.youtube.com/watch?v=AHiU8h7lBRw, 640x480, 5:25, intervallo non
  verificato.
- **Slide.** **Emoji Dick** — 10.000 frasi di Melville in emoji. / Fatto da 800 persone. / E poi
  stampato.

**L2. *Book from the Ground*, Xu Bing, dal 2003**

- **Perché.** Un romanzo scritto solo con pittogrammi e icone pubbliche, leggibile in ogni lingua.
- **Fonte.** https://www.xubing.com/en/work/details/188 [aperto dall'agente]: "a book exclusively
  written in visual language".
- **Video.** EFE, https://www.youtube.com/watch?v=17NYqJ35GpA, 1280x720, 1:02, in spagnolo
  [provato], tutto.
- **Slide.** **Un libro senza parole** — Xu Bing scrive un romanzo con le icone degli aeroporti. / Lo
  legge chiunque.

**L3. *10 PRINT CHR$(205.5+RND(1)); : GOTO 10*, Montfort e altri, MIT Press 2012**

- **Perché.** Un libro intero su una riga di codice: due segni e il caso fanno un labirinto infinito.
  Fa da ponte tra 05 e 06.
- **Fonte.** https://10print.org/ [aperto dall'agente]; il PDF è CC BY-NC-SA 3.0.
- **Immagine.** `File:Commodore 64 maze.png`, CC BY 3.0, Thomas Winningham (licenza dall'agente).
- **Video.** The Coding Train, https://www.youtube.com/watch?v=bEyTZ5ZZxZs, 1920x1080, 9:08
  [provato], 6:56-7:26.
- **Slide.** **Una riga, un libro** — Due segni e il caso: un labirinto. / Dieci autori ci hanno
  scritto un libro.

**L4. Wim Crouwel, New Alphabet, Kwadraatblad, 1967**

- **Perché.** Un alfabeto di sole linee dritte presentato in un libretto quadrato 25×25 cm: è il
  formato da mostrare per il libretto finale.
- **Fonte.** Rijksmuseum, RP-P-2012-81 [aperto dall'agente]: "Vierkant boek (zogenaamd Kwadraatblad)
  gedrukt in zwart, rood en roze".
- **Immagine.** `File:NewAlphabetSpec.png` su Commons, segnata pubblico dominio: dubbio, i diritti
  sono degli eredi.
- **Video.** https://www.youtube.com/watch?v=DAsk8Q_dFj8, 1280x720, 10:24, olandese, intervallo non
  verificato.
- **Slide.** **Un alfabeto in un quadrato** — Crouwel, 1967. / Lo specimen è un libretto.

**L5. Otl Aicher, pittogrammi di Monaco 1972**

- **Perché.** Figure costruite su una griglia di 45° e 90°: le stesse parti del corpo rimontate per
  ogni sport.
- **Fonte.** Solo secondarie [non verificato]; diritti ERCO secondo un documento del CIO non aperto.
- **Immagine.** `File:Olympic games 1972 pictogramms olympic station 0877.JPG`, CC BY 1.0, Henning
  Schlottmann (la licenza copre la foto, non i pittogrammi).
- **Video.** Olympic Games, https://www.youtube.com/watch?v=JZSajtrVxo0, 1920x1080, 4:16 [provato],
  3:00-4:10.
- **Slide.** **Una griglia, tutte le figure** — Solo 45° e 90°. / Le stesse parti, rimontate per
  ogni sport.

**L6. Isotype, Otto Neurath, Gerd Arntz, Marie Reidemeister, anni '20-'30**

- **Perché.** Omini modulari ripetuti per raccontare dati: il nonno delle icone di oggi, e un modello
  di pagina stampata.
- **Fonte.** gerdarntz.org risponde 403 [non verificato].
- **Immagine.** `File:Isotype-neurath.jpg`, CC BY 2.0 (licenza dall'agente).
- **Video.** https://www.youtube.com/watch?v=Vd9fHBl8-dw, 3360x2100, 7:35, 2:19-3:16 dai capitoli.
- **Slide.** **Un omino, mille statistiche** — Lo stesso pezzo, ripetuto e combinato.

**L7. *Code as Creative Medium*, Golan Levin e Tega Brain, MIT Press 2021**

- **Perché.** Un libro di esercizi da laboratorio, "the first book by MIT Press to be designed
  computationally": il libro stesso è impaginato dal codice.
- **Fonte.** https://github.com/golanlevin/exercises [aperto].
- **Slide.** **Un libro fatto col codice** — Gli esercizi, e anche l'impaginazione.

**L8. *Form+Code*, Casey Reas, Chandler McWilliams e LUST**

- **Perché.** Il codice raccontato per gesti di design: Repeat, Transform, Parameterize, Visualize,
  Simulate. Le parole giuste per la sezione 05.
- **Fonte.** https://formandcode.com/ [aperto dall'agente]. Anno 2010 [non verificato].
- **Slide.** **Ripeti, trasforma, parametrizza** — Il codice come gesto di design.

## 4. I video: i 25 migliori, in ordine

Misure, durata e canale li ho misurati io con yt-dlp il 28/11/2026 [provato]. Gli intervalli vengono
dai sottotitoli o dai capitoli (colonna "base"): nessun video l'ho guardato, quindi vanno visti
prima della lezione. URL: `https://www.youtube.com/watch?v=<ID>`.

| # | ID e contenuto | Misure, durata, lingua | Intervallo (base) | Sez. |
|---|---|---|---|---|
| 1 | `ZzdyfoidlzU` CNBC: Guzman e Sepulveda, la cacca che diventa gelato | 1920x1080, 4:11, en | 2:30-3:40 (sottotitoli) | 03 |
| 2 | `OjozanoZJz8` Zygel: il gioco dei dadi di Mozart, al piano | 1920x1080, 7:29, fr | 0:40-2:00 (sottotitoli) | 01 |
| 3 | `HrpCNySTo4k` Microsoft: Fluent Emoji in 3D | 1920x1080, 1:03, senza parlato | tutto | 03 |
| 4 | `0LR_lBEy7qU` Knuth: il font Punk e il caso | 1920x1080, 1:05:21, en | 32:00-34:40, o 33:40-34:40 (sottotitoli) | 02 |
| 5 | `RY--GUJbMdI` Sotheby's: le lettere di Vera Molnár | 1920x1080, 5:22, en | 1:40-3:40 (sottotitoli) | 02 |
| 6 | `uVjsPjbaaJU` Centre Pompidou: Vera Molnár | 1920x1080, 2:36, fr con sott. en | 0:20-1:40 (sottotitoli) | 01 |
| 7 | `Q4m6bQ95KNk` Unicode: come si approva un'emoji | 1920x1080, 4:03, en | 0:40-1:40 (sottotitoli) | 03 |
| 8 | `TDaTj6lqDdw` Yiying Lu: il dumpling rivisto da Unicode | 1920x1080, 4:57, en | 1:00-2:20 (sottotitoli) | 03 |
| 9 | `6WxACOHm0_g` Google: Roboto ritoccato glifo per glifo | 1920x1080, 1:59, en | 0:30-1:30 (sottotitoli) | 02 |
| 10 | `7GgHwH6E5yI` Jennifer Daniel: emoji che si sommano | 1920x1080, 23:02, en | 19:20-20:20 (sottotitoli) | 03-04 |
| 11 | `WWfbwiO8NNs` Chernoff faces sulla mappa | 1920x1080, 3:22, en | 1:05-2:10 (sottotitoli) | 03 |
| 12 | `FBFcNPa36m8` Shiffman: ShiffBot | 1920x1080, 4:08, en | 1:50-3:05 (sottotitoli) | 06 |
| 13 | `bEyTZ5ZZxZs` Coding Train: 10PRINT in p5.js | 1920x1080, 9:08, en | 6:56-7:26 (capitoli) | 05 |
| 14 | `CaF0t8QrQjE` Lieberman a Config: sistemi creativi | 1920x1080, 19:22, en | 3:30-4:45 | 04-05 |
| 15 | `63Uv_VC7nbY` Penney: font variabili | 1920x1080, 19:46, en | 3:50-5:20 (sottotitoli) | 02 |
| 16 | `mubfp9WYvvI` Jennifer 8. Lee: lo zero width joiner | 1920x1080, 55:18, en | 31:00-32:40 (sottotitoli) | 03 |
| 17 | `JZSajtrVxo0` Aicher, Monaco 1972 | 1920x1080, 4:16, en | 3:00-4:10 (sottotitoli) | 06 |
| 18 | `nZdwVKmZBmw` NABA: intervista a Munari | 1920x1080, 1:33, it | tutto | 01 o 06 |
| 19 | `LCEmiRjPEtQ` Karpathy: il vibe coding | 1920x1080, 39:31, en | 29:06-30:30 (capitoli) | 06 |
| 20 | `UGjB36RXWQ8` Frieder Nake | 1920x1080, 19:18, en | 10:00-11:45 (sottotitoli) | 01 |
| 21 | `ko3kZr5N61I` Kircher, Arca musarithmica | 3840x2160, 23:25, en | 13:53-15:18 (capitoli) | 01 |
| 22 | `KKv5RFxd1G0` *The Emoji Story*, trailer | 1920x1080, 2:03, en | 0:00-1:00 (sottotitoli) | 03 |
| 23 | `SKDhkB8g1So` Rodenbröker | 1920x1080, 16:52, en | 6:47-8:00 (capitoli) | 05 |
| 24 | `1G0MzlfMPuM` Golan Levin al TED | **850x480**, 15:33, en | 3:20-4:45 | 02 |
| 25 | `cTSXZeJnHOY` Molnár nel 1981: il robot "Vera Molnár" | **640x480**, 3:57, fr con sott. en | 3:00-3:57 (sottotitoli) | 06 |

In panchina: `QUP3fnpdIYs` (Mozart in inglese, 6:00-7:11), `Nd_RvTp17OU` (Lieberman, *Más que la
Cara*, 0:52-1:12), `mzs-IU-rJSw` (Android, quasi 4.000 emoji Noto rifinite a mano, 4:20-5:00),
`8tNESHtfkr0` (Sotheby's su Molnár, 2:20-3:00), `fXYckRgsdjI` (McCloud, 320x240), vimeo.com/20488585
(MIT Media Lab, 71 s, non misurato).

Due avvertenze. Il video di Jennifer Daniel (n. 10) ha un paio di battute da adulti: guardatelo prima.
Il n. 2 è in francese: serve una riga di traduzione in slide.

**Non trovati**: un making-of ufficiale di Apple, uno di Twemoji, un video YouTube di Google su Noto 3D
(esiste solo un mp4 di 17,7 s sulla pagina di Google Design), un'intervista a Molnár di Arte o dello
ZKM. Vimeo chiede il login a yt-dlp, quindi i video Vimeo non sono misurati.

## 5. Scaletta consigliata per sezione

La mia proposta, da adattare alla deck che c'è [mia deduzione]:

1. **01 storia combinatoria**: Llull → Kircher → Würfelspiel (video 2) → Changeable Gentlemen →
   LEGO → Nake/Nees → Molnár (video 6) → Calvino o Perec. Chiude con il numero del kit degli
   studenti.
2. **02 lettere che si generano**: Albers → Metafont (video 4) → Molnár lettere (video 5) → Mohr →
   font variabili (video 15) → GridFont.
3. **03 emoji che si combinano**: McCloud → Miffy → Chernoff (video 11) → Mii → Guzman (video 1) →
   Unicode (video 7 e 8) → Jennifer Daniel e lo ZWJ (video 10 o 16) → Open Peeps.
4. **04 il tool**: MIT Media Lab → identicons → DiceBear → Object-Oriented Faces affiancato a
   `sketch.js`.
5. **05 basi p5.js**: p5.js e McCarthy → 10PRINT dal vivo (video 13) → *Form+Code* → la policy AI di
   p5.js come ponte.
6. **06 pomeriggio con l'AI e libretto**: vibe coding (video 19) → regola d'oro → ShiffBot (video 12)
   → le sei regole → Emoji Dick, Xu Bing, Crouwel, Aicher come modelli di libretto.

## 6. Cosa è provato e cosa no

Provato:

- misure, durata, canale e lingua di tutti i 25 video, con yt-dlp, il 28/11/2026;
- le citazioni di Willison, della policy di p5.js, di Anthropic, di Stack Overflow e di METR,
  ricontrollate da me nella pagina originale;
- le licenze Commons segnate [provato], con l'API di Commons;
- i quattro sketch p5.js, aperti via API dell'editor e renderizzati in Edge.

Non provato:

- **nessun video è stato guardato**: gli intervalli vengono da sottotitoli e capitoli;
- i video Vimeo (Media Lab, Casa da Música, Nordkyn, Parrish) non sono misurati: Vimeo chiede il login;
- OpenProcessing non si è aperto (429, Cloudflare);
- le licenze degli sketch p5.js, di Decovar e delle foto di Munari e Lieberman;
- la citazione di Munari da "Disegnare un albero", le fonti primarie su Aicher, Isotype e Albers
  1931;
- il resto del tweet di Karpathy oltre la prima frase;
- i numeri secondari: Open Peeps "584,688", Nordkyn "ogni 5 minuti", Casa da Música "17
  sfaccettature", la data 2016 dei font variabili;
- il conteggio delle figure dei Changeable Gentlemen (28 o 26 per striscia);
- il "121" di Flip Flap (a me Nosy Crow risponde 403), i termini d'uso delle immagini Nintendo, Apple,
  Miffy e Nosy Crow, e le misure del video su Perec (aQgunpdKBgA, dall'agente).

Diritti, per il libretto stampato: le foto V&A (Changeable Gentlemen, Schotter, Nake) sono solo per
uso non commerciale; Molnár, Albers, Aicher, Crouwel e Arntz hanno diritti vivi anche quando la foto su
Commons è libera. In una slide a lezione è citazione; in un libretto stampato no [mia deduzione, non
un parere legale].

## 7. Raccomandazione

1. Aprite la sezione 01 con i *Changeable Gentlemen* e chiudete la 06 con le sei regole: sono i due
   riferimenti più nuovi rispetto alla deck e più vicini a quello che gli studenti fanno.
2. Guardate i primi 12 video prima del 3 dicembre: sono circa 15 minuti di intervalli in tutto
   [mia deduzione dalla somma degli intervalli].
3. Per il libretto usate solo immagini PD/CC0 o le emoji degli studenti; i riferimenti con diritti
   vivi stanno in slide.

Niente da costruire: è una ricerca per una deck. Se servisse scaricare gli intervalli dei video per
averli offline in aula, è un lavoro a parte da chiedere.

## 8. La deck dopo il 29/11

Simone ha stretto la mattina: teoria 9:30-10:03, il kit nel tool alle 10:15. La deck
`d_4cd70445e88f` è passata da 95 a 77 slide (72 visibili); la copia di prima è `d_c347517bc26f`.

1. **01 Pezzi + una regola = infinite varianti** (9:33, 12 slide): Changeable Gentlemen → Llull →
   Würfelspiel (video) → Queneau → 24 → 2.304 → Nake → Nees (video) → Molnár (video). Tolti
   Kircher, cadavre exquis, Mr. Potato Head, Calvino, Perec, Identikit e i video di Llull, Queneau e
   Nake.
2. **02 Lettere che si generano** (9:45, 12 slide visibili): Knuth, Beowolf, font variabili (con la
   riga CSS), Levin, LeWitt, p5.js. Albers, Mohr, Parrish e i video dei font variabili e di LeWitt
   sono nascosti, non tolti.
3. **03 Dentro il generatore** (9:55, 5 slide): la vecchia 03 Emoji (Chernoff, Guzman, Emoji Kitchen,
   CryptoPunks) è tolta, la storia delle emoji la fa Fabrizio il giorno 1. Al suo posto: livelli in
   una tavola 1000 × 1000, Random e seme, regole con `allowed(c)`, export PNG/JSON/griglia.
   Seme e regola sono provati sulla pagina pubblica col kit `?demo`: `randomSeed(7)` dà due volte le
   stesse 100 combinazioni; con la regola stelle/triste, 1000 Random danno 137 occhi a stella e
   nessuno con la bocca triste. Il seme nel tool non c'è: è una riga da aggiungere in `setup()`.
4. **04-06**: invariate, tranne le note (tolto "il video parte muto": in Present ora partono con
   l'audio, M per il muto) e il primo punto del Programma.
