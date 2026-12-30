#!/usr/bin/env python3
"""Dark Matter Beats 1.0 TEST: Stephans samples donkerder/droger/holler
afgestemd op Patterns 1.1 (Ah Dek-klankwereld benaderd; eigen verwerking +
synthese, geen audio uit video's). Leest ../../samples-dark-matter,
schrijft app/dsp/samples.c (22050 Hz mono 16-bit, zelfde formaat).
Gebruik: gen_dm_beats10.py OUT.c"""
import sys, wave, struct, os, math

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "samples-dark-matter")
SR = 22050
# bestand, naam, maxsec, lowpass Hz, piek, sat, sub-niveau (F1-sinus, eigen synthese)
SAMPLES = [
    ("01_kick.wav",          "KICK",   0.30, 2600, 0.89, 1.15, 0.20),  # holler, sub eronder
    ("02_rumble.wav",        "RUMBLE", 0.40,  420, 0.80, 1.10, 0.14),  # donker bed, maskeert Patterns niet
    ("03_closed_hat.wav",    "CL HAT", 0.09, 6200, 0.55, 1.00, 0.0),   # droger, minder scherp
    ("04_open_hat.wav",      "OP HAT", 0.20, 5200, 0.50, 1.00, 0.0),
    ("05_metallic.wav",      "METAL",  0.40, 3400, 0.70, 1.05, 0.0),   # lager/droger metaal
    ("06_bassstab.wav",      "STAB",   0.35,  950, 0.75, 1.10, 0.08),  # diepere stab
    ("08_bassline.wav",      "BASSLN", 0.67,  300, 0.78, 1.05, 0.10),  # rond, onder acid/bassln van Patterns
    ("09_clap_generated.wav","CLAP",   0.16, 4000, 0.65, 1.00, 0.0),   # droge, donkere clap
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

def process(fn, maxsec, lp_hz, peak, sat, sub):
    y = load(os.path.join(SRC, fn))[: int(maxsec * SR)]
    a = 1 - math.exp(-2 * math.pi * lp_hz / SR)   # eenpolig laagdoorlaat
    out, s = [], 0.0
    for i, v in enumerate(y):
        s += a * (v - s)
        v = math.tanh(sat * s) / math.tanh(sat) if sat != 1.0 else s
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

lines = ["/* Dark Matter Beats 1.0 test: Stephans samples donkerder/droger (gen_dm_beats10.py) */",
         '#include "samples.h"', ""]
table, total = [], 0
for idx, (fn, name, maxsec, lp, peak, sat, sub) in enumerate(SAMPLES):
    d = process(fn, maxsec, lp, peak, sat, sub)
    total += len(d)
    lines.append(f"static const int16_t s{idx}[{len(d)}] = {{")
    for k in range(0, len(d), 16):
        lines.append("    " + ", ".join(map(str, d[k:k + 16])) + ",")
    lines.append("};")
    table.append(f'    {{s{idx}, {len(d)}u, "{name}"}},')
lines += ["", "const smp_t SMP[SMP_N] = {"] + table + ["};", ""]
open(sys.argv[1], "w").write("\n".join(lines))
print("ok", total, "waarden,", total * 2, "Bytes")
