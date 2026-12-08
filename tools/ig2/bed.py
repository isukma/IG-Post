# -*- coding: utf-8 -*-
"""Musik latar sederhana, dibuat sendiri. A minor, 84 BPM, 30 detik.
Dipasang pada volume rendah di bawah narasi (lihat Bagian 6 sistem desain)."""
import numpy as np, wave

SR = 44100
DUR = 30.0
BPM = 84


def nada(f, t, amp):
    # dasar + oktaf lembut, sedikit detune supaya tidak kering
    return amp * (np.sin(2 * np.pi * f * t)
                  + 0.30 * np.sin(2 * np.pi * f * 2.0 * t)
                  + 0.18 * np.sin(2 * np.pi * (f * 1.004) * t))


def buat(keluaran="/home/claude/ig2/bed_layar.wav"):
    n = int(SR * DUR)
    t = np.arange(n) / SR
    x = np.zeros(n)

    # pad: Am - F - C - G, satu akor per dua birama
    akor = [(220.00, 261.63, 329.63),   # Am
            (174.61, 220.00, 261.63),   # F
            (261.63, 329.63, 392.00),   # C
            (196.00, 246.94, 293.66)]   # G
    per = DUR / 4
    for i, ak in enumerate(akor):
        a, b = int(i * per * SR), int((i + 1) * per * SR)
        seg = t[a:b] - t[a]
        env = np.minimum(1.0, seg / 0.9) * np.minimum(1.0, (per - seg) / 1.4)
        env = np.clip(env, 0, 1)
        for f0 in ak:
            x[a:b] += nada(f0, seg, 0.14) * env

    # denyut lembut mengikuti tempo
    bt = 60.0 / BPM
    puls = 0.5 + 0.5 * np.cos(2 * np.pi * t / (bt * 2))
    x *= (0.86 + 0.14 * puls)

    # tapis lolos-rendah sederhana supaya tidak menutupi suara
    k = 180
    ker = np.ones(k) / k
    x = np.convolve(x, ker, mode="same")

    # redam awal dan akhir
    fade = int(SR * 1.2)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)

    x = x / (np.max(np.abs(x)) + 1e-9) * 0.75
    d = (x * 32767).astype(np.int16)
    st = np.repeat(d[:, None], 2, axis=1).tobytes()
    w = wave.open(keluaran, "wb")
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(st); w.close()
    return keluaran


if __name__ == "__main__":
    print(buat())
