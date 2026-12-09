#!/usr/bin/env python3
"""Does the simplest near-duplicate check see through the edits a "variants loop" makes?

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-09-intel-variants/neardup.py

A defender's question, on a synthetic frame made here (no one's footage): take one image, make the
variants a templated loop makes (colour grade, re-crop to another aspect, caption overlay, re-encode),
and measure the Hamming distance of a 64-bit difference hash against the original, beside the distance
between unrelated frames. Platforms use sturdier hashes than this (Meta's PDQ and TMK+PDQF are public);
if the weakest one already links the variants, the stronger ones do too. Writes results.json beside this file.
"""
import io
import json
import os
import random

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1280, 720


def frame(seed):
    """A synthetic 'filmed' frame: soft gradients, blobs and edges, deterministic by seed."""
    r = random.Random(seed)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    c0 = [r.randint(0, 255) for _ in range(3)]
    c1 = [r.randint(0, 255) for _ in range(3)]
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c0[i] * (1 - t) + c1[i] * t) for i in range(3)))
    for _ in range(14):
        x, y, s = r.randint(0, W), r.randint(0, H), r.randint(40, 260)
        col = tuple(r.randint(0, 255) for _ in range(3))
        if r.random() < 0.5:
            d.ellipse([x - s, y - s, x + s, y + s], fill=col)
        else:
            d.rectangle([x - s, y - s // 2, x + s, y + s // 2], fill=col)
    return img.filter(ImageFilter.GaussianBlur(3))


def dhash(img, n=8):
    g = img.convert("L").resize((n + 1, n), Image.LANCZOS)
    px = list(g.getdata())
    bits = 0
    for row in range(n):
        for col in range(n):
            bits = (bits << 1) | (1 if px[row * (n + 1) + col] > px[row * (n + 1) + col + 1] else 0)
    return bits


def ham(a, b):
    return bin(a ^ b).count("1")


def grade(img):
    img = ImageEnhance.Color(img).enhance(1.35)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    return ImageEnhance.Brightness(img).enhance(1.08)


def caption(img):
    out = img.copy()
    d = ImageDraw.Draw(out)
    d.rectangle([0, int(H * 0.80), W, int(H * 0.92)], fill=(0, 0, 0))
    d.text((40, int(H * 0.84)), "HOOK VARIANT 7: you will not believe this", fill=(255, 255, 255))
    return out


def recrop_square(img):
    left = (W - H) // 2
    return img.crop((left, 0, left + H, H))


def recrop_vertical(img):
    w = int(H * 9 / 16)
    left = (W - w) // 2
    return img.crop((left, 0, left + w, H))


def reencode(img):
    buf = io.BytesIO()
    img.resize((640, 360)).save(buf, "JPEG", quality=40)
    return Image.open(io.BytesIO(buf.getvalue())).convert("RGB")


VARIANTS = [
    ("colour grade", grade),
    ("caption bar overlay", caption),
    ("re-encode, half size, JPEG q40", reencode),
    ("grade + caption + re-encode", lambda i: reencode(caption(grade(i)))),
    ("re-crop to 1:1 (centre)", recrop_square),
    ("re-crop to 9:16 (centre)", recrop_vertical),
    ("grade + caption + 9:16 + re-encode", lambda i: reencode(recrop_vertical(caption(grade(i))))),
]


def main():
    n = 200
    frames = [frame(s) for s in range(n)]
    base = [dhash(f) for f in frames]
    # unrelated pairs: every frame against the next one
    unrelated = sorted(ham(base[i], base[(i + 1) % n]) for i in range(n))
    out = {"frames": n, "hash": "dHash 64-bit", "unrelated": {
        "min": unrelated[0], "p05": unrelated[n // 20], "median": unrelated[n // 2]}, "variants": []}
    # threshold: the 5th percentile of unrelated distances, i.e. a 5% false-link rate on this toy set
    thr = unrelated[n // 20]
    for name, fn in VARIANTS:
        ds = sorted(ham(base[i], dhash(fn(frames[i]))) for i in range(n))
        linked = sum(1 for x in ds if x < thr)
        out["variants"].append({"variant": name, "median": ds[n // 2], "p95": ds[int(n * 0.95)],
                                "linked_below_unrelated_p05": linked, "of": n})
    out["threshold_bits"] = thr
    with open(os.path.join(HERE, "results.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("unrelated pairs: min %d, p05 %d, median %d bits of 64" % (unrelated[0], thr, unrelated[n // 2]))
    for v in out["variants"]:
        print("%-38s median %2d  p95 %2d  linked %3d of %d" % (
            v["variant"], v["median"], v["p95"], v["linked_below_unrelated_p05"], v["of"]))


if __name__ == "__main__":
    main()
