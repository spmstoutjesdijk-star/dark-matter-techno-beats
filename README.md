> **Part of a pair:** Dark Matter Techno Beats is made to be played together with [Dark Matter Techno Patterns](https://thefirmwarehub.com/firmware/darkmattertechnopatterns/) on a second FM-1 — Beats carries the rhythm, Patterns carries the industrial techno sounds. Source: [dark-matter-techno-patterns](https://github.com/spmstoutjesdijk-star/dark-matter-techno-patterns).

**Video:** [Dark Matter in 60 seconds](docs/dark-matter-60s.mp4) — Beats + Patterns together on two FM-1s.

# Dark Matter Techno Beats

<img src="docs/card.png" width="180" alt="Dark Matter Techno Beats">

Dear FM-1 friends,

I'm a huge fan of Ah Dek's live techno sets with his Dirtywave M8s
([video](https://youtu.be/Vpwlq2RbdC4)). I was hoping to achieve something
similar with the FM-1s. I've tried several firmwares and got pretty far,
though not quite there yet. So I decided to have two firmwares made (with
AI — real coders/programmers, sorry, but if it works, it works):
**Dark Matter Techno Beats** and **Dark Matter Techno Patterns**.

With Dark Matter Techno Beats, I use the first FM-1 for those classic
rumbling techno beats. With Dark Matter Techno Patterns, I use the second
FM-1 for the techno "melodies" — though honestly, that's often more of a
collection of industrial metallic techno sounds.

For anyone looking for something similar, I'm sharing the firmwares.
Curious to see what creations everyone comes up with!

Rumble on, dudes!!

---

**Maker: Dark Matter** · Version 2.3 (`DM-AMPER 2.3`) · Firmware identity `FM-1_931020300`

Hard, industrial live techno beats for the M-VAVE FM-1, built as one
half of a two-FM-1 liveset: this unit carries the beats and rhythm,
while [Dark Matter Techno Patterns](https://github.com/spmstoutjesdijk-star/dark-matter-techno-patterns)
(version 2.4) adds the industrial techno sounds and metal on the second
unit. Beats 2.3 + Patterns 2.4 are the current pair and replace
Beats 1.0 + Patterns 1.1.

Version 2.3 is the DJ version: punch-in effects on the black keys, a
master filter that is always under knob 1, direct part/route keys,
auto-DJ and IDEA, which invents new parts live — plus a harder, more
industrial sound than 1.0, with steel clang, grit and machine rumble.

Fork of [AmperBeats](https://github.com/Zedehzedeh/AmperBeats) 1.0.1 by
Ambrosius Amper (MPL-2.0), on fm1-base / felucca-bsp. See `CREDITS.md`,
`LICENSE` and `DARK-MATTER.md`.

## Sound and presets

- 135 BPM, F minor, starts on GROOVE.
- Tracks: KICK, RUMBLE, CL HAT, OP HAT, METAL, STAB, BASSLN, CLAP.
- **The kick never stops**, including in the breaks; off-beat rumble
  underneath, compressor sidechain on the kick.
- 16 presets from intro to peak and outro (list and set route below).

## Playing live (no separate DJ mode)

The controls below are always live on the playing screen — there is no
DJ mode to enter first. Press **HOME** at any time to return to the
playing screen (menus closed).

- **Black keys 1-11 are punch-in effects: hold a key** and the effect is
  on, release it and you are back to the clean groove:
  1 GATE, 2 CRUSH, 3 LOWCUT, 4 DROP, 5 WASH, 6 ROLL, 7 PUMP, 8 DRIVE,
  9 RISER, 10 SUB, 11 STUTTER. (Only exception: in REC / live recording
  the black keys select tracks, as before.)
- **Knob 1 is always the master filter**, also while a menu is open.
  Turn it down for a sweep, back up to open the set again.
- **SELECT** chooses a track; then **knob 2 = that track's filter
  cutoff, knob 3 = resonance, knob 4 = level**.
- **White keys 1-8** mute / unmute tracks 1-8.
- **White keys 9 / 10** step to the previous / next preset on the set
  route (see below); the change lands on the bar.
- **White key 11 = INTRO, 12 = OUTRO, 13 = GROOVE, 14 = HEAVY,
  15 = BREAK, 16 = PEAK**: jump straight to that part of the set.
- **SEQ + white key 1-16** still switches directly to any of the 16
  presets; **SAVE + white key** still saves a pattern.
- **PLAY tap** starts in GROOVE / stops. **Hold PLAY** (or press
  **ARP**) for **auto-DJ**: the set walks the route by itself, one
  preset every 8 bars, until you choose a preset by hand.

### IDEA: invent a new part

- **SELECT** a track, then **hold EDIT and press white key 3**: IDEA
  invents a new part for that track while the set keeps playing. Press
  again for another variant.
- **Hold EDIT + white key 4 = IDEA ALL**: new parts for all tracks at
  once. **Hold EDIT + white key 1 = UNDO**: the previous part returns.
- **HOME** or switching preset restores the original preset parts.
- IDEA lives **in RAM only**. Nothing is written to flash unless you
  explicitly save the pattern yourself with **SAVE**.

### Set route

The 16 presets connect into one set. Play them in this order, a few
bars each (white keys 9/10 walk this route, auto-DJ walks it for you):

**1 -> 9 -> 2 -> 10 -> 5 -> 11 -> 3 -> 12 -> 14 -> 4 -> 7 -> 15 -> 16 -> 6 -> 13 -> 8**

Presets: 1 INTRO, 2 GROOVE, 3 PEAK HEAVY, 4 BREAK, 5 GROOVE 2,
6 PEAK2 HEAVY, 7 BREAK 2, 8 OUTRO, 9 INTRO 2, 10 GROOVE 3,
11 GROOVE 4, 12 PEAK3 HEAVY, 13 PEAK4 HEAVY, 14 FILL BREAK,
15 REBUILD, 16 TRANSIT.

The EDIT/ENV/SEL/LFO/FX/GLO menus from AmperBeats are still there for
deeper editing; knob 1 stays the master filter even inside them.

## MIDI clock and playing the pair together

This unit follows external MIDI clock/start/stop over USB and TRS
automatically. Pressing PLAY locally makes this unit the master again,
with clock-out over USB; after one second without incoming clock it
also returns to master at the last tempo.

For the pair, **Beats is the clock master and Patterns is the
follower**: route Beats' USB clock-out through a computer, DAW (for
example Renoise) or USB MIDI host to the Patterns unit, or let the DAW
be master for both units. The TRS jack on the FM-1 is **MIDI in only**,
so a direct TRS cable from Beats to Patterns cannot carry the clock.

## Install

Install `dark-matter-techno-beats-amper-2.3.fwsc` from the GitHub
release with M-Flasher or the [Firmware Hub](https://thefirmwarehub.com).
**Make a full flash backup first**, install at low volume, one unit at
a time, and check the startup screen shows `DM-AMPER 2.3`.

> **Warning:** the first boot of this version overwrites pattern slots
> 1-16 with the presets above. Back up your own patterns first.

After installing, press **HOME + white key 13 (GROOVE)** to load the
start preset. The tempo is **135 BPM**. If an old autosave shows
144 BPM, turn the **ALGORITHM knob** until the screen shows
**TEMPO 135**. There is **no TOOLS -> NEW** in this firmware: **SAVE
saves the pattern**, it does not start a new one.

Samples, presets and logo are built into the `.fwsc` itself — nothing
else to load. A sample bank left in flash by AmperBeats is ignored: the
built-in Dark Matter samples always play (bank upload/erase is
disabled, the old bank is left untouched in flash).

SHA-256 (`dark-matter-techno-beats-amper-2.3.fwsc`):
`8371fb94e23cbee3452da6039a04985cc476d7e59228cd8d0fbd3419cd5d4d5b`

## Sounds

Kick, rumble, hats, metal, stab and bassline are the maker's own
samples (Dark Matter), heavily processed for this version and
published with the maker's permission; the clap was generated by the
maker. Samples, presets and logo are built into the `.fwsc` itself.

## Building

Full source is in this repository (`app/`, `base/`, `tools/`, `tests/`).
See the upstream AmperBeats documentation for the toolchain; `build.sh`
builds the firmware package. The `tools/gen_dm_beats*.py` scripts
generate the built-in sounds; `tools/gen_dm_beats23.py` builds the
2.3 sound set.

## Licence

MPL-2.0, see `LICENSE`. Built on fm1-base by Charles Vestal and
contributors and felucca-bsp, from Felucca by Leo Kuroshita
(Hügelton Instruments); see `CREDITS.md` and `base/CREDITS.md`.
