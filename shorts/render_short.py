#!/usr/bin/env python3
"""Mesin YouTube Shorts @15ukma v2 — tanpa narasi, 5 format bergiliran, tema warna bergiliran.

python3 render_short.py spec.json [--bg-dir DIR] [--out DIR]

Format adegan ("type"):
  card   : kicker + teks besar + sub (kata muncul satu per satu; kata kunci *bertanda bintang* diberi aksen)
  chat   : mockup ponsel FIKTIF, gelembung pesan muncul berurutan, lalu label "RED FLAG" pada pesan bertanda
  quiz   : "SCAM or LEGIT?" + hitung mundur 3-2-1 + jawaban
  count  : angka besar + teks tanda bahaya
  myth   : MYTH dicoret -> FACT
Spec: slug, title, theme (alert|cyber|mint|violet|sunset), mood (tense|calm|upbeat), seed, scenes[], description, tags.
Semua teks ditulis sendiri; contoh pesan bersifat fiktif (tanpa nama/nomor/merek nyata).
"""
import json, os, argparse, subprocess, math, random, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
_fc = {}
def F(sz, w="Bold"):
    k = (int(sz), w)
    if k not in _fc:
        p = FD + f"Inter-{w}.otf"
        if not os.path.exists(p): p = FD + "Inter-ExtraBold.otf"
        _fc[k] = ImageFont.truetype(p, int(sz))
    return _fc[k]

THEMES = {
    "alert":  dict(bg1=(18, 8, 10),  bg2=(54, 12, 18),  acc=(255, 70, 70),  acc2=(255, 196, 0)),
    "cyber":  dict(bg1=(6, 14, 30),  bg2=(16, 36, 74),  acc=(0, 214, 255),  acc2=(255, 196, 0)),
    "mint":   dict(bg1=(6, 22, 22),  bg2=(10, 52, 48),  acc=(45, 230, 170), acc2=(255, 110, 90)),
    "violet": dict(bg1=(16, 8, 34),  bg2=(44, 18, 84),  acc=(190, 120, 255), acc2=(255, 210, 70)),
    "sunset": dict(bg1=(30, 10, 8),  bg2=(78, 30, 12),  acc=(255, 150, 40), acc2=(90, 200, 255)),
}
WHITE, MUTED, DARK = (246, 248, 252), (176, 188, 210), (12, 16, 28)
X0, X1 = 90, 990
Y0, Y1 = 300, 1380

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def pop(t): t = max(0.0, min(1.0, t)); return 1 + 0.25 * (1 - t) ** 2

def make_bg(th, bgdir=None, kind=None):
    if bgdir and kind and os.path.exists(os.path.join(bgdir, f"{kind}.png")):
        return Image.open(os.path.join(bgdir, f"{kind}.png")).convert("RGB").resize((W, H))
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(th["bg1"][i] * (1 - t) + th["bg2"][i] * t) for i in range(3)))
    gc = tuple(min(255, c + 14) for c in th["bg1"])
    for x in range(0, W, 96): d.line([(x, 0), (x, H)], fill=gc)
    for y in range(0, H, 96): d.line([(0, y), (W, y)], fill=gc)
    glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
    g.ellipse([-420, -420, 640, 640], fill=tuple(int(c * 0.6) for c in th["acc"]))
    g.ellipse([W - 560, H - 700, W + 460, H + 320], fill=tuple(int(c * 0.45) for c in th["acc2"]))
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.9)
    d = ImageDraw.Draw(img)
    d.text((X0, 150), "@15ukma", font=F(44), fill=WHITE)
    d.text((X0 + d.textlength("@15ukma  ", font=F(44)), 158), "scam & cyber safety", font=F(34, "Medium"), fill=MUTED)
    return img

def tokens(text):
    out = []
    for m in re.finditer(r"\*([^*]+)\*|(\S+)", text):
        if m.group(1):
            for w in m.group(1).split(): out.append((w, True))
        else: out.append((m.group(2), False))
    return out

def flow(d, toks, font, maxw):
    lines, cur, cw = [], [], 0
    sp = d.textlength(" ", font=font)
    for w, k in toks:
        ww = d.textlength(w, font=font)
        if cur and cw + sp + ww > maxw: lines.append(cur); cur, cw = [], 0
        cur.append((w, k, ww)); cw += (sp if len(cur) > 1 else 0) + ww
    if cur: lines.append(cur)
    return lines, sp

def words_block(img, text, t, y, size, th, start=0.0, per=0.07, color=WHITE, maxw=X1 - X0, center=False, weight="ExtraBold", x0=X0):
    d = ImageDraw.Draw(img, "RGBA")
    while True:
        f = F(size, weight); lines, sp = flow(d, tokens(text), f, maxw)
        if len(lines) * size * 1.16 <= 640 or size <= 46: break
        size -= 4
    lh = int(size * 1.16); i = 0
    for ln in lines:
        lw = sum(w for _, _, w in ln) + sp * (len(ln) - 1)
        x = x0 + ((maxw - lw) / 2 if center else 0)
        for w, k, ww in ln:
            tt = t - (start + i * per); i += 1
            if tt < 0: x += ww + sp; continue
            a = ease(tt / 0.18); s = pop(tt / 0.22); col = th["acc2"] if k else color
            if k and s <= 1.01:
                d.rounded_rectangle([x - 8, y + 6, x + ww + 8, y + size * 1.08], radius=10, fill=th["acc"] + (70,))
            if s > 1.01:
                fs = F(size * s, weight)
                d.text((x - (d.textlength(w, font=fs) - ww) / 2, y - (size * s - size) / 2), w, font=fs, fill=col + (int(255 * a),))
            else:
                d.text((x, y), w, font=f, fill=col + (int(255 * a),))
            x += ww + sp
        y += lh
    return y, start + i * per

def kicker(img, label, t, y, acc, center=False):
    d = ImageDraw.Draw(img, "RGBA"); kf = F(40); a = ease(t / 0.2)
    kw = d.textlength(label, font=kf); x = X0 + ((X1 - X0 - kw - 44) / 2 if center else 0)
    d.rounded_rectangle([x, y, x + kw + 44, y + 64], radius=14, fill=acc + (int(255 * a),))
    d.text((x + 22, y + 10), label, font=kf, fill=DARK + (int(255 * a),))
    return y + 96

def src_line(img, src):
    if src:
        ImageDraw.Draw(img, "RGBA").text((X0, Y1 - 10), "Source: " + src, font=F(28, "Medium"), fill=MUTED + (230,))

def sc_card(img, sc, t, th):
    y = Y0 + 300
    if sc.get("kicker"): y = kicker(img, sc["kicker"], t, y, th["acc"])
    y, end = words_block(img, sc["text"], t, y, 108 if sc.get("big") else 88, th)
    if sc.get("sub"): words_block(img, sc["sub"], t, y + 28, 50, th, start=end + 0.15, per=0.04, color=th["acc2"], weight="SemiBold")
    src_line(img, sc.get("src"))

def sc_chat(img, sc, t, th):
    d = ImageDraw.Draw(img, "RGBA")
    px0, py0, px1, py1 = 150, 330, 930, 1130
    d.rounded_rectangle([px0, py0, px1, py1], radius=60, fill=(14, 18, 28, 248), outline=(84, 94, 116, 255), width=6)
    d.rounded_rectangle([px0 + 24, py0 + 24, px1 - 24, py0 + 124], radius=30, fill=(32, 38, 52, 255))
    d.ellipse([px0 + 50, py0 + 46, px0 + 102, py0 + 98], fill=(96, 106, 128, 255))
    d.text((px0 + 124, py0 + 42), sc.get("sender", "Unknown number"), font=F(38), fill=WHITE)
    d.text((px0 + 124, py0 + 88), "fictional example", font=F(24, "Medium"), fill=MUTED)
    y = py0 + 160; bf = F(38, "Medium"); maxw = px1 - px0 - 120
    nm = len(sc["msgs"]); flag_t = 0.4 + nm * 0.9 + 0.3
    for i, m in enumerate(sc["msgs"]):
        st = 0.3 + i * 0.9; tt = t - st
        if tt < 0: break
        a = ease(tt / 0.25); off = int((1 - a) * 30)
        lines, sp = flow(d, tokens(m["text"]), bf, maxw - 44)
        bh = len(lines) * 50 + 36
        bw = max(sum(w for _, _, w in ln) + sp * (len(ln) - 1) for ln in lines) + 44
        bx = px0 + 40
        d.rounded_rectangle([bx, y + off, bx + bw, y + off + bh], radius=26, fill=(46, 54, 74, int(255 * a)))
        yy = y + off + 18
        for ln in lines:
            x = bx + 22
            for w, k, ww in ln:
                d.text((x, yy), w, font=bf, fill=(th["acc2"] if k else WHITE) + (int(255 * a),)); x += ww + sp
            yy += 50
        extra = 0
        if m.get("flag") and t > flag_t + i * 0.5:
            fa = ease((t - flag_t - i * 0.5) / 0.2)
            d.rounded_rectangle([bx - 6, y - 6, bx + bw + 6, y + bh + 6], radius=30, outline=th["acc"] + (int(255 * fa),), width=7)
            lab = "RED FLAG: " + m["flag"]; lf = F(30); lw = d.textlength(lab, font=lf)
            lx = bx + 10
            d.rounded_rectangle([lx, y + bh + 10, lx + lw + 28, y + bh + 60], radius=12, fill=th["acc"] + (int(255 * fa),))
            d.text((lx + 14, y + bh + 17), lab, font=lf, fill=DARK + (int(255 * fa),)); extra = 62
        y += bh + 30 + extra
    if sc.get("caption"):
        words_block(img, sc["caption"], t, 1180, 56, th, start=flag_t + nm * 0.3, per=0.04, center=True)

def sc_quiz(img, sc, t, th):
    d = ImageDraw.Draw(img, "RGBA")
    y = kicker(img, "SCAM or LEGIT?", t, Y0 + 20, th["acc"], center=True)
    d.rounded_rectangle([X0, y + 10, X1, y + 400], radius=30, fill=(255, 255, 255, 26), outline=(255, 255, 255, 70), width=3)
    words_block(img, sc["text"], t, y + 50, 52, th, start=0.2, per=0.025, maxw=X1 - X0 - 80, weight="SemiBold", x0=X0 + 40)
    reveal = sc.get("reveal_at", 3.5)
    if t < reveal:
        rem = reveal - t
        if rem <= 3:
            n = math.ceil(rem); s = pop((1 - (rem - (n - 1))) / 0.3)
            nf = F(220 * s, "ExtraBold"); txt = str(n); tw = d.textlength(txt, font=nf)
            d.text(((W - tw) / 2, 950 - (220 * s - 220) / 2), txt, font=nf, fill=th["acc2"] + (255,))
        cf = F(38, "SemiBold"); msg = "Answer in the comments before the reveal"
        d.text(((W - d.textlength(msg, font=cf)) / 2, 1260), msg, font=cf, fill=MUTED)
    else:
        tt = t - reveal
        y2 = kicker(img, sc["answer"], tt, 930, th["acc"], center=True)
        words_block(img, sc["why"], tt, y2 + 10, 52, th, start=0.15, per=0.035, center=True, weight="SemiBold")
    src_line(img, sc.get("src"))

def sc_count(img, sc, t, th):
    d = ImageDraw.Draw(img, "RGBA")
    s = pop(t / 0.3); nf = F(380 * s, "ExtraBold"); txt = sc["n"]; tw = d.textlength(txt, font=nf)
    d.text(((W - tw) / 2, 360 - (380 * s - 380) / 2), txt, font=nf, fill=th["acc"] + (255,))
    y, end = words_block(img, sc["text"], t, 820, 84, th, start=0.25, per=0.06, center=True)
    if sc.get("sub"): words_block(img, sc["sub"], t, y + 24, 48, th, start=end + 0.2, per=0.03, center=True, color=th["acc2"], weight="SemiBold")
    src_line(img, sc.get("src"))

def sc_myth(img, sc, t, th):
    d = ImageDraw.Draw(img, "RGBA")
    y = kicker(img, "MYTH", t, Y0 + 80, (160, 166, 180))
    y2, end = words_block(img, sc["myth"], t, y, 72, th, start=0.15, per=0.05, color=(205, 210, 222))
    strike = ease((t - end - 0.3) / 0.35)
    if strike > 0:
        f = F(72, "ExtraBold"); yy = y
        lines, sp = flow(d, tokens(sc["myth"]), f, X1 - X0)
        for ln in lines:
            lw = sum(w for _, _, w in ln) + sp * (len(ln) - 1)
            d.line([(X0, yy + 46), (X0 + lw * strike, yy + 46)], fill=th["acc"] + (255,), width=10); yy += int(72 * 1.16)
    ft = t - end - 0.8
    if ft > 0:
        y3 = kicker(img, "FACT", ft, y2 + 60, th["acc"])
        words_block(img, sc["fact"], ft, y3, 80, th, start=0.1, per=0.05)
    src_line(img, sc.get("src"))

SCENES = dict(card=sc_card, chat=sc_chat, quiz=sc_quiz, count=sc_count, myth=sc_myth)

def frame(base, sc, t, th, elapsed, total):
    img = base.copy(); d = ImageDraw.Draw(img, "RGBA")
    if sc.get("type", "card") != "chat":
        d.rounded_rectangle([56, Y0 - 40, W - 56, Y1 + 40], radius=40, fill=(6, 10, 20, 120))
    SCENES[sc.get("type", "card")](img, sc, t, th)
    p = elapsed / total
    d.rounded_rectangle([X0, 236, X1, 248], radius=6, fill=(255, 255, 255, 50))
    d.rounded_rectangle([X0, 236, X0 + int((X1 - X0) * p), 248], radius=6, fill=th["acc"] + (255,))
    return img

def music(seconds, path, seed=7, mood="tense"):
    """Bed sintesis aditif buatan sendiri (bebas klaim hak cipta)."""
    sr = 44100; n = int(seconds * sr); t = np.arange(n) / sr; rng = random.Random(seed)
    prog = {"tense": [[57, 60, 64], [53, 57, 60], [55, 58, 62], [52, 56, 59]],
            "calm": [[48, 52, 55], [53, 57, 60], [57, 60, 64], [55, 59, 62]],
            "upbeat": [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]}[mood]
    rng.shuffle(prog)
    bpm = {"tense": 100, "calm": 84, "upbeat": 116}[mood]; beat = 60 / bpm; bar = beat * 4
    out = np.zeros(n); noise = np.random.default_rng(seed)
    for k in range(int(math.ceil(seconds / bar)) + 1):
        s0 = int(k * bar * sr)
        if s0 >= n: break
        s1 = min(n, int((k + 1) * bar * sr) + sr // 2)
        seg = t[s0:s1] - k * bar; env = np.minimum(1, seg / 0.6) * np.exp(-np.maximum(0, seg - bar) * 4)
        for m in prog[k % 4]:
            fq = 440 * 2 ** ((m - 69) / 12)
            out[s0:s1] += 0.6 * env * (np.sin(2 * np.pi * fq * seg) + 0.25 * np.sin(2 * np.pi * 2 * fq * seg))
        for b in range(8):
            bs = int((k * bar + b * beat / 2) * sr)
            if bs >= n: break
            L = min(int(0.16 * sr), n - bs); tt = np.arange(L) / sr
            if b % 2 == 0: out[bs:bs + L] += 0.9 * np.sin(2 * np.pi * (60 + 50 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 18)
            out[bs:bs + L] += 0.12 * noise.standard_normal(L) * np.exp(-tt * 60)
    out /= np.max(np.abs(out)) + 1e-9
    fi = int(0.05 * sr); fo = int(0.8 * sr)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0.3, fo)
    raw = path + ".raw"; (out * 0.6 * 32767).astype(np.int16).tofile(raw)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", raw,
                    "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-ac", "2", path], check=True)
    os.remove(raw)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--bg-dir"); ap.add_argument("--out", default="out")
    a = ap.parse_args(); spec = json.load(open(a.spec)); os.makedirs(a.out, exist_ok=True)
    th = THEMES[spec.get("theme", "cyber")]; scenes = spec["scenes"]; total = sum(s["dur"] for s in scenes)
    assert total <= 59, "Shorts harus < 60 detik"
    base = make_bg(th, a.bg_dir, spec.get("theme"))
    aud = os.path.join(a.out, spec["slug"] + "_music.m4a"); music(total, aud, spec.get("seed", 7), spec.get("mood", "tense"))
    mp4 = os.path.join(a.out, spec["slug"] + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", aud, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4],
                          stdin=subprocess.PIPE)
    el = 0.0
    for sc in scenes:
        for fr in range(int(round(sc["dur"] * FPS))):
            t = fr / FPS
            ff.stdin.write(np.asarray(frame(base, sc, t, th, el + t, total), dtype=np.uint8).tobytes())
        el += sc["dur"]
    ff.stdin.close(); ff.wait()
    print(json.dumps({"mp4": mp4, "seconds": total, "size_mb": round(os.path.getsize(mp4) / 1e6, 2)}))

if __name__ == "__main__":
    main()
