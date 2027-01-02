#!/usr/bin/env python3
"""Dark Matter Beats 2.3 TEST (DJ IDEA-paar, 2027-01-02): Stephan testte
2.2 op hardware, IDEA werkt goed, maar geluid "nog niet industrieel
genoeg". Alleen samples industrieler dan 2.2 (= harde 1.1-samples):
meer parallelle distortion-band/grit, meer staalclang (inharmonische
FM-partialen in F), drogere/hardere hats, metal, stab en clap,
machine-rumble met meer middenband. Halverwege gekalibreerd: sample-
pieken gelijk of iets lager dan 2.2 (balans blijft, geen modder),
sub iets terug. Eigen verwerking van Stephans samples + eigen synthese,
GEEN DanZai-materiaal, geen audio uit referentievideo's.
Leest ../../samples-dark-matter, schrijft app/dsp/samples.c
(22050 Hz mono 16-bit, zelfde formaat). Gebruik: gen_dm_beats11.py OUT.c"""
import sys, wave, struct, os, math

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "samples-dark-matter")
SR = 22050
# bestand, naam, maxsec, lowpass Hz, piek, sat, sub-niveau, grit
# grit = parallelle distortion-band-mix (0 = uit); band = s - laagdoorlaat(s)
# bestand, naam, maxsec, lowpass, piek, sat, sub, grit, clang-mix
# clang = inharmonische staalpartialen (F-basis), kort wegstervend
SAMPLES = [
    ("01_kick.wav",          "KICK",   0.30, 3800, 0.82, 7.50, 0.18, 0.50, 0.10),  # meer distortion-band + klik, sub blijft
    ("02_rumble.wav",        "RUMBLE", 0.40,  650, 0.70, 4.50, 0.12, 0.45, 0.06),  # machine-bed, meer midden
    ("03_closed_hat.wav",    "CL HAT", 0.09, 8200, 0.48, 1.80, 0.0,  0.28, 0.12),  # droger, staalachtiger
    ("04_open_hat.wav",      "OP HAT", 0.20, 7000, 0.44, 1.75, 0.0,  0.28, 0.10),
    ("05_metallic.wav",      "METAL",  0.40, 5200, 0.62, 2.60, 0.0,  0.55, 0.30),  # rauw staal, hoorbare clang
    ("06_bassstab.wav",      "STAB",   0.35, 1600, 0.70, 4.00, 0.07, 0.45, 0.18),  # hardere, drogere stab
    ("08_bassline.wav",      "BASSLN", 0.67,  420, 0.70, 2.80, 0.09, 0.25, 0.04),  # meer drive, blijft rond
    ("09_clap_generated.wav","CLAP",   0.16, 6000, 0.58, 2.40, 0.0,  0.45, 0.15),  # droge industriele clap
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

def process(fn, maxsec, lp_hz, peak, sat, sub, grit, clang=0.0):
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
        if clang:  # staalclang: inharmonische partialen op F2-basis, eigen synthese
            t = i / SR
            v += clang * (0.55 * math.sin(2 * math.pi * 87.31 * 2.76 * t) * math.exp(-t / 0.045)
                          + 0.38 * math.sin(2 * math.pi * 87.31 * 4.07 * t) * math.exp(-t / 0.030)
                          + 0.26 * math.sin(2 * math.pi * 87.31 * 5.40 * t) * math.exp(-t / 0.020)
                          + 0.16 * math.sin(2 * math.pi * 87.31 * 7.91 * t) * math.exp(-t / 0.012))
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

lines = ["/* Dark Matter Beats 2.3 test: industrieelere samples (gen_dm_beats23.py) */",
         '#include "samples.h"', ""]
table, total = [], 0
for idx, (fn, name, maxsec, lp, peak, sat, sub, grit, clang) in enumerate(SAMPLES):
    d = process(fn, maxsec, lp, peak, sat, sub, grit, clang)
    total += len(d)
    lines.append(f"static const int16_t s{idx}[{len(d)}] = {{")
    for k in range(0, len(d), 16):
        lines.append("    " + ", ".join(map(str, d[k:k + 16])) + ",")
    lines.append("};")
    table.append(f'    {{s{idx}, {len(d)}u, "{name}"}},')
lines += ["", "const smp_t SMP[SMP_N] = {"] + table + ["};", ""]
open(sys.argv[1], "w").write("\n".join(lines))
print("ok", total, "waarden,", total * 2, "Bytes")
