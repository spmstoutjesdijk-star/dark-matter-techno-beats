#!/usr/bin/env python3
"""Dark Matter Beats 1.1 TEST (hardere testversie naast gepubliceerde 1.0):
hard-techno richting "Heavy Distortion Session" (referentie van Stephan,
2026-12-30) benaderd met eigen verwerking van Stephans samples + eigen
sub-syntheses, GEEN audio uit de video, geen exacte kopie. Zelfde 16
presets/steps/levels als 1.0; alleen de samples veranderen: kick met
parallelle distortion-band (zwaar vervormde hard-techno kick, sub/rumble
behouden), rauwer rumble-bed, agressievere hats/metal/stab/clap.
Pieken vrijwel gelijk aan 1.0 (karakter harder, niet alles luider).
Leest ../../samples-dark-matter, schrijft app/dsp/samples.c
(22050 Hz mono 16-bit, zelfde formaat). Gebruik: gen_dm_beats11.py OUT.c"""
import sys, wave, struct, os, math

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "samples-dark-matter")
SR = 22050
# bestand, naam, maxsec, lowpass Hz, piek, sat, sub-niveau, grit
# grit = parallelle distortion-band-mix (0 = uit); band = s - laagdoorlaat(s)
SAMPLES = [
    ("01_kick.wav",          "KICK",   0.30, 3200, 0.82, 6.00, 0.20, 0.35),  # zwaar vervormde kick, sub blijft
    ("02_rumble.wav",        "RUMBLE", 0.40,  520, 0.72, 3.50, 0.14, 0.30),  # rauwer bed, maskeert Patterns niet
    ("03_closed_hat.wav",    "CL HAT", 0.09, 7600, 0.50, 1.45, 0.0,  0.18),  # agressiever, piek iets terug
    ("04_open_hat.wav",      "OP HAT", 0.20, 6400, 0.46, 1.40, 0.0,  0.18),
    ("05_metallic.wav",      "METAL",  0.40, 4200, 0.65, 1.90, 0.0,  0.35),  # rauw metaal
    ("06_bassstab.wav",      "STAB",   0.35, 1250, 0.72, 3.00, 0.08, 0.30),  # hardere stab
    ("08_bassline.wav",      "BASSLN", 0.67,  340, 0.72, 2.20, 0.10, 0.15),  # meer drive, blijft rond
    ("09_clap_generated.wav","CLAP",   0.16, 5200, 0.60, 1.80, 0.0,  0.30),  # droge, hardere clap
]

def load(path):
    w = wave.open(path)
    n, ch, sw, rate = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
    raw = w.readframes(n)
    assert sw == 2 and rate == 44100, (path, sw, rate)
    x = list(struct.unpack("<%dh" % (n * ch), raw))
    if ch == 2:
        x = [(x[i] + x[i + 1]) / 2 for i in range(0, len(x), 2)]
    return [(x[i] + x[i + 1]) / 2 / 32767 for i in range(0, len(x) - 1, 2)]

def process(fn, maxsec, lp_hz, peak, sat, sub, grit):
    y = load(os.path.join(SRC, fn))[: int(maxsec * SR)]
    a = 1 - math.exp(-2 * math.pi * lp_hz / SR)   # eenpolig laagdoorlaat
    ab = 1 - math.exp(-2 * math.pi * 220 / SR)    # band-splitsing voor grit
    out, s, sb = [], 0.0, 0.0
    for i, v in enumerate(y):
        s += a * (v - s)
        sb += ab * (s - sb)                       # laag deel; band = s - sb
        v = math.tanh(sat * s) / math.tanh(sat) if sat != 1.0 else s
        if grit:  # parallelle distortion op de middenband, laag blijft schoon/diep
            band = s - sb
            v += grit * math.tanh(5.0 * band) / math.tanh(5.0) * math.exp(-i / (0.16 * SR))
        if sub:  # eigen F1-sub (43,65 Hz), snel wegstervend
            v += sub * math.sin(2 * math.pi * 43.65 * i / SR) * math.exp(-i / (0.09 * SR))
        out.append(v)
    pk = max(abs(v) for v in out) or 1
    g = peak / pk
    fade = min(len(out), int(0.005 * SR))
    res = []
    for i, v in enumerate(out):
        if i >= len(out) - fade:
            v *= (len(out) - i) / fade
        res.append(max(-32767, min(32767, int(round(v * g * 32767)))))
    rms = math.sqrt(sum((v / 32767) ** 2 for v in res) / len(res))
    print(fn, len(res), "pk %.2f rms %.3f" % (peak, rms))
    return res

lines = ["/* Dark Matter Beats 1.1 test: hardere samples, distorted kick (gen_dm_beats11.py) */",
         '#include "samples.h"', ""]
table, total = [], 0
for idx, (fn, name, maxsec, lp, peak, sat, sub, grit) in enumerate(SAMPLES):
    d = process(fn, maxsec, lp, peak, sat, sub, grit)
    total += len(d)
    lines.append(f"static const int16_t s{idx}[{len(d)}] = {{")
    for k in range(0, len(d), 16):
        lines.append("    " + ", ".join(map(str, d[k:k + 16])) + ",")
    lines.append("};")
    table.append(f'    {{s{idx}, {len(d)}u, "{name}"}},')
lines += ["", "const smp_t SMP[SMP_N] = {"] + table + ["};", ""]
open(sys.argv[1], "w").write("\n".join(lines))
print("ok", total, "waarden,", total * 2, "Bytes")
