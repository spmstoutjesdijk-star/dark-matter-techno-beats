# Dark Matter Techno Beats (DM-AMPER 2.3)

Fork van AmperBeats 1.0.1 (Zedehzedeh/AmperBeats, MPL-2.0; fm1-base/felucca-bsp),
commit e0d1b8b803a907fc8c15beac7852a3de3a4e77f4. Maker: Dark Matter.
Identiteit FM-1_93100 (id_prefix FM-1_931; upstream FM-1_2673..).

Wijzigingen: Dark Matter-logo-splash "TECHNO BEATS / DM-AMPER 0.1",
samples van de maker ingebouwd als default set (kick/rumble/cl hat/op hat/metal/
stab/bassline + gegenereerde clap; 22050 Hz mono, staarten getrimd),
8 presets (patterns 1-8: intro/groove/peak/break/groove2/peak2/break2/outro,
135 BPM, locks/conditions/retrigs, naam op scherm bij keuze), start op groove,
compressor-sidechain op kick, MIDI clock-in (USB+TRS, FA/FB/FC, tempo-meting;
1 s geen F8 = weer master met clock-out).
Eerste DM-boot zet presets 1-8 (overschrijft die plekken) en compressor-defaults;
daarna blijven eigen patronen staan. Bestaande samplebank in flash blijft
voorrang houden boven de ingebouwde set (Sample Workshop om te wissen/vervangen).

v0.2: 16 presets (1-8 als 0.1 + 9 intro2, 10 groove3, 11 groove4, 12 peak3,
13 peak4, 14 fill, 15 rebuild, 16 transit), meer locks/conditions/retrigs,
polymeter tracklengtes (metal/stab 12/14), uur-setkaart in installatienotitie.
Seeding vult alleen lege plekken (rsv 0xD2): eigen 0.1-patronen blijven staan.
De maker testte 0.1 beide units samen: "dit is het".

v0.3: De maker vond 0.1 beter dan 0.2: presets 1-8 exact als 0.1, alleen
9-16 erbij in 0.1-stijl. Polymeter (0.2) helemaal verwijderd, geen
conditions in 9-16, 0.2-locks/conditions die aan 1-8 waren toegevoegd
verwijderd; 0.1-conditions in 1-8 blijven. Eerste 0.3-boot forceert
preset-update 1-16 (rsv 0xD3, backup nodig).

v0.3.1: zelfde samplebank-fix als Patterns (flash-bank genegeerd,
ingebouwde samples spelen altijd; upload/wissen geblokkeerd, oude bank
blijft in flash). Presets/samples exact als 0.3, rsv blijft 0xD3.

v1.0 TEST (naast goedgekeurde 0.3.1; De maker koos 2026-12-30
"Bouw nu de Beats-testversie" nadat Patterns 1.1 goed klonk en
gepubliceerd is): alleen samples opnieuw verwerkt
(tools/gen_dm_beats10.py, samples van de maker + eigen F1-sub,
geen audio uit video) donkerder/droger/holler passend bij
Patterns 1.1. Kick LP 2,6k + sub, piek 0.89; rumble LP 420,
piek 0.80; cl/op hat LP 6,2/5,2k, piek 0.55/0.50, korter;
metal LP 3,4k piek 0.70; stab LP 950 piek 0.75 + sub;
bassln LP 300 piek 0.78 + sub; clap LP 4k piek 0.65, korter.
Steps/levels/locks/conditions exact 0.3.1 (app.c-diff alleen
marker/rsv/commentaar); kick stopt nooit, sidechain, bank-fix,
clock-in behouden. Host: dm.txt geslaagd; upstream-suite
identiek aan 0.3.1 (7 ok, zelfde fails door DM-defaults).
Host-render groove peak -12,1 dBFS rms -20,1 (0.3.1: -12,1/-20,3),
preset 13 PEAK 4 -12,1/-19,3 (0.3.1: -12,1/-19,4), geen clipping.
Marker DM-AMPER 1.0, rsv 0xE0 forceert preset-update 1-16
(backup), identiteit FM-1_93100-familie (pakket FM-1_931010000),
image 264984 B, .fwsc 616816 B SHA-256
6be8a13168c9ff064c164b867ade23ed31fd06b43f8e526d52a88af18fe61b8d.
ZIP release/dark-matter-techno-beats-amper-1.0.zip 371801 B.

## Beats 1.1 HARD TEST (2026-12-30, naast gepubliceerde 1.0)
De maker koos "Maak een hardere testversie in deze stijl" bij
"Dark Matter Techno: Heavy Distortion Session"
(https://youtu.be/82hOZR3SMFc): hard techno, zwaar vervormde
kicks, industriële texturen, hypnotische modulaire lijnen.
Benaderd met eigen verwerking van samples van de maker + eigen
F1-sub (tools/gen_dm_beats11.py), geen audio uit de video,
geen exacte kopie. Alleen samples veranderd; presets/steps/
levels/locks exact 1.0 (app.c-diff alleen marker/rsv/
commentaar). Kick drive 6,0 + parallelle grit-band, piek
0,89->0,82, RMS 0,450->0,492; rumble drive 3,5 piek 0,72;
hats/metal/stab/bassln/clap agressiever met pieken iets
terug (RMS +0,8..+2 dB per sample). Kick stopt nooit,
sidechain, bank-fix, clock-in behouden. Host: dm.txt ok
(7 ok / 16 upstream-fail door DM-defaults, als 1.0).
Host-render groove peak -12,1 dBFS rms -19,3 (1.0: -12,1/-20,1),
preset 13 PEAK 4 -12,1/-18,3 (1.0: -12,1/-19,3), geen clipping.
Marker DM-AMPER 1.1, rsv 0xE1 forceert preset-update 1-16
(backup), identiteit FM-1_93100-familie (pakket
FM-1_931010100), image 264984 B, .fwsc 616816 B SHA-256
29772ea1a9ef1b7d3a2dd25b296ea5dfdd87d0849b43c38e533501fa3b441e02.
ZIPs release/dark-matter-techno-beats-amper-1.1.zip en
gecombineerd release/dark-matter-hard-testpaar-beats-1.1-patterns-1.2.zip.
gepubliceerde benchmark.

## Beats 2.0 DJ TEST (2026-12-31, naast live 1.0 en goedgekeurd hard 1.1)
De maker testte hard paar Beats 1.1 + Patterns 1.2 op hardware
("1.1 en 1.2 zijn goed") en vroeg testversies in Beats/Patterns-
stijl gebaseerd op derden THE LAST DJ SYNTH. Eigen implementatie
op AmperBeats-fork, geen materiaal van derden-code/geluiden/teksten (All rights
reserved); alleen functionele speelideeen vertaald. Samples
byte-identiek aan 1.1, presets/steps/levels/route exact 1.1,
kick stopt nooit, sidechain/bank-fix/clock-in behouden.
Nieuw: DJ-modus (ARP buiten REC toggelt; in REC blijft ARP
TRIG-menu). Zwarte toetsen 1-8 = punch-in vasthouden:
GATE/CRUSH/LOWCUT/DROP(alleen kick)/WASH/ROLL/PUMP/DRIVE,
combineerbaar, post-compressor in engine (eng_dj_set).
Knop 1 in DJ-modus zonder menu = masterfilter (127 open);
SELECT blijft spoor kiezen, laagspelen buiten DJ exact 1.1.
Presetnamen: PEAK HEAVY, FILL BREAK (kit-delen).
Niet haalbaar: echo/looper/song-mode (RAM+pool vol; echo-buffer
gaf .bss/pool-overflow en pool-headroom-fail, vervangen door
DRIVE), 12 tracks (engine is 8 tracks), tape-stop/reverse
(geen buffer). Host: dm.txt ok incl. DJ expects; upstream
7 ok/16 fail identiek aan 1.1. Host-render groove peak
-12,1 dBFS, PEAK4 -12,1/-18,3, geen clipping.
Marker DM-AMPER 2.0, rsv 0xE4 forceert preset-update 1-16
(backup), identiteit FM-1_931020000, image 267516 B,
.fwsc 616816 B SHA-256
7b9c69452b54b2525f3012d2a9af7c0a2bdc0dc83fc5f9187ef396d7e13591ba.
ZIPs release/dark-matter-techno-beats-amper-2.0.zip en
gecombineerd release/dark-matter-dj-testpaar-beats-2.0-patterns-2.0.zip.

## Beats 2.1 DJ UX TEST (2026-12-31, naast live 1.0, hard 1.1, DJ 2.0)
De maker testte Beats 2.0 + Patterns 2.0 op hardware, was niet
tevreden: "Ik vind de interface en het gebruikersgemak van the
last dj veel fijner werken". 2.1 = UX eerst, eigen implementatie
van de functionele principes (geen materiaal van derden-code/geluiden/teksten/
schermen). Samples byte-identiek aan hard 1.1 (cmp), presets/
steps/levels/route exact, kick stopt nooit, bank-fix/clock-in.
UX 2.0 -> 2.1: ARP-DJ-modus weg; zwarte toetsen 1-11 ALTIJD
punch-in (GATE/CRUSH/LOWCUT/DROP/WASH/ROLL/PUMP/DRIVE + nieuw
RISER/SUB/STUTTER, geen audiobuffer), uitzondering alleen REC/
live (spoor kiezen/wissen). Knop 1 ALTIJD masterfilter (127
open), ook in menu's; knop 2/3/4 zonder menu = cutoff/reso/level
gekozen spoor (SELECT kiest), in menu = waarden 1-3, PRESETS-
knop = waarde 4. Wit 1-8 = mute spoor, wit 9/10 = route
vorige/volgende, wit 11/12 = INTRO/OUTRO, wit 13-16 =
GROOVE/HEAVY/BREAK/PEAK; SEQ+wit en SAVE+wit blijven. HOME =
altijd speelscherm (menu dicht, REC uit). PLAY tik = start in
GROOVE/stop, PLAY vasthouden 0,6 s of ARP = auto-DJ langs route
elke 8 maten, handmatige presetkeuze stopt auto. Schermkop =
presetnaam (+AUTO), voetregel wit/K1, lichten volgen wit-layout.
Bewust niet: song-opname (UX-prioriteit, niet geprobeerd),
echo/looper/tape-stop/reverse (audiobuffer-overflow in 2.0),
12 tracks (engine 8), wit 1-8 speelt geen spoor meer buiten
live-opname (MIDI-noten wel). Host: dm.txt ok incl. nieuwe UX
expects (punch zonder modus, K1, K2-cutoff, mute, HEAVY/route,
HOME, auto-DJ wissel na 8 maten); upstream Beats 4 ok/19 fail
(2.0: 7/16; extra basic/lfo/src verwachten oude bediening:
wit speelt spoor, K1 = menuwaarde). Host-render groove
-12,1 dBFS rms -19,0, PEAK4 -12,1/-18,3, geen clipping.
Marker DM-AMPER 2.1, rsv 0xE5 forceert preset-update 1-16 +
startpreset GROOVE (backup), identiteit FM-1_931020100,
image 268220 B, .fwsc 616816 B SHA-256
67099cbb0ca74c4b25aaa54d38f1dab1fa836641b956ae4a48dd6d6514f0fca9.
ZIPs release/dark-matter-techno-beats-amper-2.1.zip en
gecombineerd release/dark-matter-dj-testpaar-beats-2.1-patterns-2.1.zip.

## Dark Matter Beats 2.2 (IDEA-testbuild, 2026-12-31)
Alles van DJ UX 2.1 exact (bediening, presets/steps/levels/route,
samples byte-identiek aan hard Beats 1.1, cmp geverifieerd) plus
IDEA: EDIT vasthouden + wit 3 = nieuwe partij voor SELECT-spoor,
tijdens spelen, elke druk nieuwe variant (scherm IDEA <spoor>
VARIANT n); EDIT+wit 1 = UNDO vorige partij; EDIT+wit 4 = IDEA
ALL alle sporen. Tools-banner onderaan + wit 1/3/4 lichten op
zolang EDIT vastgehouden wordt. HOME herstelt originele
presetpartijen, presetwissel laadt origineel uit bank; IDEA
alleen live RAM (seq/lk/cd), flash alleen via expliciet SAVE.
Generator eigen implementatie (geen code, geluid of tekst van derden overgenomen):
materiaal = bestaande presetpartijen zelfde spoor (muteren/
lenen zelfde deel), euclidisch, antwoord-skelet stap 7/10/14;
dichtheid naar deel intro/groove/break/peak; alleen toegestane
stappen per rol: kick altijd 0/4/8/12 (+hooguit pickup stap 15),
rumble alleen off-beat 3/7/11/15, ophat off-beat, clap 5/13(+15),
bassln grondtoon stap 1. Tune-locks alleen F-mineur 64/72/82/90,
filter-lock 60-104, retrig op laatste hit; nooit locks op
CC79/80/81/95. In REC/live geen IDEA (spoor kiezen blijft).
Host: dm.txt volledig ok incl. IDEA-expects (kick 4369->20753
pickup, undo exact terug, hat verandert, IDEA ALL rumble
off-beat 1092, HOME origineel, presetwissel origineel);
upstream 4 ok/19 fail = identiek aan 2.1. Renders groove
-12,1 dBFS rms -19,0, PEAK4 -12,1/-18,3, IDEA ALL-variant
groove -12,1/-19,5, geen clipping. Marker DM-AMPER 2.2,
rsv 0xE7 forceert preset-update 1-16 + startpreset GROOVE,
identiteit FM-1_931020200, .fwsc 616816 B SHA-256
e18727f0a4b8ff6be23b6547d175bfa9d4a5f073481f8c86b6cd80cae6ba61ec.
ZIPs release/dark-matter-techno-beats-amper-2.2.zip en
gecombineerd release/dark-matter-dj-testpaar-beats-2.2-patterns-2.2.zip.
2.2 staat ernaast. Hardwaretest nodig.

## Dark Matter Beats 2.3 (DJ IDEA-testbuild, 2027-01-02)
De maker testte Beats 2.2 + Patterns 2.2 op hardware: IDEA werkt
goed, maar geluid "nog niet industrieel genoeg"; hij koos meteen
geluid aanpakken. Alles van 2.2 exact (bediening, IDEA,
presets/steps/levels/route, 135 BPM F mineur, kick stopt nooit,
MIDI clock-in, bank-fix) behalve samples + splash-fix. Diff app.c
vs 2.2 = alleen splash/rsv. Samples via tools/gen_dm_beats23.py
(eigen verwerking samples van de maker + eigen synthese, geen materiaal
van derden): meer parallelle distortion-band/grit op kick/rumble/
hats/metal/stab/clap, staalclang (inharmonische FM-partialen op
F2) op metal/stab/clap/hats/kick, drogere hats, machine-rumble
met meer middenband, sub iets terug. Halverwege gekalibreerd:
sample-pieken gelijk/iets lager dan 2.2, RMS per spoor binnen
+/-0,9 dB van 2.2 (balans blijft). Splash-fix: 2.2 toonde fout
"DM-AMPER 2.1"; 2.3 toont exact "DM-AMPER 2.3" (ook APP_VERSION
2.3, was 2.0). Host: dm.txt volledig ok incl. IDEA/UNDO/HOME/
presetwissel, kick op tel (seq0 4369, IDEA-pickup 20753, rumble
off-beat 1092); upstream 4 ok/19 fail = identiek aan 2.2.
Host-render dm.wav piek -12,1 dBFS rms -19,1, geen clipping;
hostbewijs, geen hardwarebewijs. Marker DM-AMPER 2.3, rsv 0xE9
forceert preset-update 1-16 + startpreset GROOVE, identiteit
FM-1_931020300, image 271288 B, .fwsc 616816 B SHA-256
8371fb94e23cbee3452da6039a04985cc476d7e59228cd8d0fbd3419cd5d4d5b.
ZIP release/dark-matter-dj-testpaar-beats-2.3-patterns-2.3.zip.

Beats 2.3 is als helft van het paar Beats 2.3 + Patterns 2.4 op hardware goedgekeurd door de maker en gepubliceerd als GitHub-release v2.3. Identiteit FM-1_931020300.
