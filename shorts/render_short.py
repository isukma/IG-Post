#!/usr/bin/env python3
"""Perakit YouTube Shorts @15ukma (tanpa narasi): teks kinetik di atas latar Canva + musik sintesis sendiri.

python3 render_short.py spec.json --bg-dir backgrounds/ --out out/
spec.json: {"slug","title","scenes":[{"bg":"hook|step|outro","kicker","text","sub","src","dur"}], "seed"}
Latar dicari di bg-dir: hook.png, step.png, outro.png (1080x1920). Bila tidak ada, dipakai gradien navy.
"""
import json, os, sys, argparse, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
def F(sz, w="Bold"): return ImageFont.truetype(FD + f"Inter-{w}.otf", sz)
ACC = {"hook": (245, 183, 0), "step": (45, 212, 191), "outro": (255, 90, 95)}
WHITE, MUTED = (245, 247, 250), (170, 184, 208)
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 90, 990, 330, 1380   # di luar UI Shorts (judul, tombol)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def fallback_bg(kind):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(11 + 9 * t), int(22 + 16 * t), int(44 + 28 * t)))
    a = ACC[kind]
    for x in range(0, W, 90): d.line([(x, 0), (x, H)], fill=(26, 42, 74))
    for y in range(0, H, 90): d.line([(0, y), (W, y)], fill=(26, 42, 74))
    glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
    g.ellipse([-380, -380, 620, 620], fill=tuple(int(c * 0.55) for c in a))
    g.ellipse([W - 520, H - 640, W + 420, H + 300], fill=tuple(int(c * 0.40) for c in a))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.85)
    d = ImageDraw.Draw(img)
    d.text((90, 150), "@15ukma", font=F(44, "Bold"), fill=(245, 247, 250))
    d.text((90 + d.textlength("@15ukma  ", font=F(44, "Bold")), 158), "scam & cyber safety", font=F(34, "Medium"), fill=(170, 184, 208))
    return img

def load_bg(bgdir, kind):
    p = os.path.join(bgdir or "", f"{kind}.png")
    if bgdir and os.path.exists(p):
        return Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    return fallback_bg(kind)

def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: cur = t
            else:
                if cur: out.append(cur)
                cur = w
        out.append(cur)
    return out

def layout(scene):
    """Siapkan baris teks dan ukuran font yang muat di zona aman."""
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    size = 104 if scene["bg"] == "hook" else 84
    while True:
        f = F(size, "ExtraBold")
        lines = wrap(tmp, scene["text"], f, SAFE_X1 - SAFE_X0)
        h = len(lines) * int(size * 1.18)
        if h <= 620 or size <= 52: return f, lines, size
        size -= 4

def draw_scene(base, scene, t, total_t, idx, n):
    img = base.copy(); d = ImageDraw.Draw(img, "RGBA"); acc = ACC[scene["bg"]]
    # panel kaca gelap di belakang teks agar terbaca di atas latar apa pun
    d.rounded_rectangle([60, SAFE_Y0 - 40, W - 60, SAFE_Y1 + 20], radius=36, fill=(8, 16, 34, 150))
    f0, lines0, size0 = layout(scene)
    est = (100 if scene.get("kicker") else 0) + len(lines0) * int(size0 * 1.18)
    if scene.get("sub"): est += 24 + 58 * len(wrap(d, scene["sub"], F(48, "SemiBold"), SAFE_X1 - SAFE_X0))
    y = SAFE_Y0 + max(10, (SAFE_Y1 - 60 - SAFE_Y0 - est) // 2)
    if scene.get("kicker"):
        kf = F(40, "Bold"); a = ease(t / 0.25)
        kw = d.textlength(scene["kicker"], font=kf)
        d.rounded_rectangle([SAFE_X0, y, SAFE_X0 + kw + 44, y + 64], radius=14, fill=acc + (int(255 * a),))
        d.text((SAFE_X0 + 22, y + 10), scene["kicker"], font=kf, fill=(10, 18, 36, int(255 * a)))
        y += 100
    f, lines, size = layout(scene); lh = int(size * 1.18)
    for i, ln in enumerate(lines):
        st = 0.15 + i * 0.22; a = ease((t - st) / 0.35)
        if a <= 0: continue
        dy = int((1 - a) * 40)
        d.text((SAFE_X0, y + dy), ln, font=f, fill=WHITE + (int(255 * a),)); y += lh
    if scene.get("sub"):
        sf = F(48, "SemiBold"); st = 0.15 + len(lines) * 0.22 + 0.2; a = ease((t - st) / 0.35)
        if a > 0:
            y += 24
            for ln in wrap(d, scene["sub"], sf, SAFE_X1 - SAFE_X0):
                d.text((SAFE_X0, y), ln, font=sf, fill=acc + (int(255 * a),)); y += 58
    if scene.get("src"):
        srf = F(28, "Medium"); d.text((SAFE_X0, SAFE_Y1 - 30), "Source: " + scene["src"], font=srf, fill=MUTED + (220,))
    # bilah progres atas
    p = (idx + min(1, t / scene["dur"])) / n
    d.rounded_rectangle([90, 250, W - 90, 262], radius=6, fill=(255, 255, 255, 50))
    d.rounded_rectangle([90, 250, 90 + int((W - 180) * p), 262], radius=6, fill=acc + (255,))
    return img

def music(seconds, path, seed=7):
    """Bed ambient sintesis aditif (Am-F-C-G), dibuat sendiri: bebas klaim hak cipta."""
    sr = 44100; n = int(seconds * sr); t = np.arange(n) / sr
    rng = random.Random(seed)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    bar = 4.0; out = np.zeros(n)
    for k in range(int(math.ceil(seconds / bar))):
        s0 = int(k * bar * sr); s1 = min(n, int((k + 1) * bar * sr) + sr)
        seg = t[s0:s1] - k * bar
        env = np.minimum(1, seg / 1.2) * np.exp(-np.maximum(0, seg - bar) * 3)
        for m in chords[k % 4]:
            fq = 440 * 2 ** ((m - 69) / 12)
            out[s0:s1] += env * (np.sin(2 * np.pi * fq * seg) + 0.3 * np.sin(2 * np.pi * fq * 2 * seg + rng.random()))
        # denyut lembut
        for b in range(8):
            bs = int((k * bar + b * 0.5) * sr)
            if bs >= n: break
            L = min(int(0.12 * sr), n - bs); tt = np.arange(L) / sr
            out[bs:bs + L] += 0.25 * np.sin(2 * np.pi * 110 * tt) * np.exp(-tt * 30)
    out /= np.max(np.abs(out)) + 1e-9
    fade = int(1.5 * sr); out[:fade] *= np.linspace(0, 1, fade); out[-fade:] *= np.linspace(1, 0, fade)
    pcm = (out * 0.5 * 32767).astype(np.int16)
    raw = path + ".raw"; pcm.tofile(raw)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", raw,
                    "-af", "aecho=0.8:0.6:120:0.25,loudnorm=I=-18:TP=-2", "-ar", "48000", "-ac", "2", path], check=True)
    os.remove(raw)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--bg-dir"); ap.add_argument("--out", default="out")
    a = ap.parse_args(); spec = json.load(open(a.spec)); os.makedirs(a.out, exist_ok=True)
    scenes = spec["scenes"]; total = sum(s["dur"] for s in scenes)
    assert total <= 59, "Shorts harus < 60 detik"
    bgs = {k: load_bg(a.bg_dir, k) for k in ACC}
    wav = os.path.join(a.out, spec["slug"] + "_music.m4a"); music(total, wav, spec.get("seed", 7))
    mp4 = os.path.join(a.out, spec["slug"] + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4],
                          stdin=subprocess.PIPE)
    for i, sc in enumerate(scenes):
        nf = int(sc["dur"] * FPS); last_static = None
        for fr in range(nf):
            tt = fr / FPS
            if tt > 2.2 and last_static is not None:
                frame = last_static
            else:
                im = draw_scene(bgs[sc["bg"]], sc, tt, total, i, len(scenes))
                frame = np.asarray(im, dtype=np.uint8).tobytes()
                if tt > 2.2: last_static = frame
            # bilah progres tetap bergerak: gambar ulang tiap 0,5 dtk setelah animasi teks selesai
            if tt > 2.2 and fr % 15 == 0:
                im = draw_scene(bgs[sc["bg"]], sc, tt, total, i, len(scenes))
                frame = last_static = np.asarray(im, dtype=np.uint8).tobytes()
            ff.stdin.write(frame)
    ff.stdin.close(); ff.wait()
    print(json.dumps({"mp4": mp4, "seconds": total, "size_mb": round(os.path.getsize(mp4) / 1e6, 2)}))

if __name__ == "__main__":
    main()
