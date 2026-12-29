# Dark Matter Techno Beats (DM-AMPER 0.3.1)

Fork van AmperBeats 1.0.1 (Zedehzedeh/AmperBeats, MPL-2.0; fm1-base/felucca-bsp),
commit e0d1b8b803a907fc8c15beac7852a3de3a4e77f4. Maker: Dark Matter.
Identiteit FM-1_93100 (id_prefix FM-1_931; upstream FM-1_2673..).

Wijzigingen: Dark Matter-logo-splash "TECHNO BEATS / DM-AMPER 0.1",
de makers samples ingebouwd als default set (kick/rumble/cl hat/op hat/metal/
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
de maker testte 0.1 beide units samen: "dit is het".

v0.3: de maker vond 0.1 beter dan 0.2: presets 1-8 exact als 0.1, alleen
9-16 erbij in 0.1-stijl. Polymeter (0.2) helemaal verwijderd, geen
conditions in 9-16, 0.2-locks/conditions die aan 1-8 waren toegevoegd
verwijderd; 0.1-conditions in 1-8 blijven. Eerste 0.3-boot forceert
preset-update 1-16 (rsv 0xD3, backup nodig).

v0.3.1: zelfde samplebank-fix als Patterns (flash-bank genegeerd,
ingebouwde samples spelen altijd; upload/wissen geblokkeerd, oude bank
blijft in flash). Presets/samples exact als 0.3, rsv blijft 0xD3.

Publicatievoorbereiding 2026-12-29: versie 0.3.1 is op echte
hardware getest en goedgekeurd door de maker. De maker (Dark Matter)
bevestigde dat de gebruikte samples van hem zijn en dat hij ze mag
publiceren. Identiteit FM-1_93100 was vrij in de Firmware
Hub-catalogus van 2026-12-29. Upstream: AmperBeats 1.0.1,
https://github.com/Zedehzedeh/AmperBeats (MPL-2.0), fm1-base/felucca-bsp.
