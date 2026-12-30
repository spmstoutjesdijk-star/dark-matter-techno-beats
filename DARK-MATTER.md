# Dark Matter Techno Beats (DM-AMPER 1.0)

Fork van AmperBeats 1.0.1 (Zedehzedeh/AmperBeats, MPL-2.0; fm1-base/felucca-bsp),
commit e0d1b8b803a907fc8c15beac7852a3de3a4e77f4. Maker: Dark Matter.
Identiteit FM-1_93100 (id_prefix FM-1_931; upstream FM-1_2673..).

Wijzigingen: Dark Matter-logo-splash "TECHNO BEATS / DM-AMPER 0.1",
Stephans samples ingebouwd als default set (kick/rumble/cl hat/op hat/metal/
stab/bassline + gegenereerde clap; 22050 Hz mono, staarten getrimd),
8 presets (patterns 1-8: intro/groove/peak/break/groove2/peak2/break2/outro,
135 BPM, locks/conditions/retrigs, naam op scherm bij keuze), start op groove,
compressor-sidechain op kick, MIDI clock-in (USB+TRS, FA/FB/FC, tempo-meting;
1 s geen F8 = weer master met clock-out).
Eerste DM-boot zet presets 1-8 (overschrijft die plekken) en compressor-defaults;
daarna blijven eigen patronen staan. Bestaande samplebank in flash blijft
voorrang houden boven de ingebouwde set (Sample Workshop om te wissen/vervangen).
Privé testbuild: samples niet publiceren tot rechten duidelijk zijn.
Publicatie pas na hardwaretest.

v0.2: 16 presets (1-8 als 0.1 + 9 intro2, 10 groove3, 11 groove4, 12 peak3,
13 peak4, 14 fill, 15 rebuild, 16 transit), meer locks/conditions/retrigs,
polymeter tracklengtes (metal/stab 12/14), uur-setkaart in installatienotitie.
Seeding vult alleen lege plekken (rsv 0xD2): eigen 0.1-patronen blijven staan.
Stephan testte 0.1 beide units samen: "dit is het".

v0.3: Stephan vond 0.1 beter dan 0.2: presets 1-8 exact als 0.1, alleen
9-16 erbij in 0.1-stijl. Polymeter (0.2) helemaal verwijderd, geen
conditions in 9-16, 0.2-locks/conditions die aan 1-8 waren toegevoegd
verwijderd; 0.1-conditions in 1-8 blijven. Eerste 0.3-boot forceert
preset-update 1-16 (rsv 0xD3, backup nodig).

v0.3.1: zelfde samplebank-fix als Patterns (flash-bank genegeerd,
ingebouwde samples spelen altijd; upload/wissen geblokkeerd, oude bank
blijft in flash). Presets/samples exact als 0.3, rsv blijft 0xD3.

v1.0 (naast goedgekeurde 0.3.1; Stephan koos 2026-12-30
"Bouw nu de Beats-testversie" nadat Patterns 1.1 goed klonk en
gepubliceerd is): alleen samples opnieuw verwerkt
(tools/gen_dm_beats10.py, Stephans samples + eigen F1-sub,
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
Stephan testte 1.0 op hardware 2026-12-30: "ja 1.0 is goed";
gepubliceerd als GitHub-release v1.0. 0.3.1 blijft als geschiedenis.
