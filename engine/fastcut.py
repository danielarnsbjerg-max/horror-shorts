"""Fast-cut short assembler for the new Midnight Stories format.

Real AI video clips, a cut every ~1.5-2.5 s, big word-chunk captions, stings and
whooshes. Usage: python3 -m engine.fastcut <spec.py> <out.mp4>

spec.py defines SPEC = {
  "segments": [ {"clip": "clips/a.mp4", "ss": 0.0, "dur": 2.0, "vo": "vo/1.mp3",
                 "cap": "YOUR REFLECTION JUST SMILED.", "zoom": (1.0, 1.12),
                 "sting": False, "whisper": False, "flash": False, "speed": 1.0}, ...],
  "hook": "text shown in a banner over the first 2 s" (optional),
  "end": {"text": "WOULD YOU\nTURN AROUND?", "dur": 2.2, "clip": ..., "ss": ...},
  "grade": "cold" | "nightvision",
}
A segment lasts max(dur, vo length + 0.25). Captions are split into 1-3 word chunks
timed across the line.
"""
import math, os, subprocess, sys, wave, runpy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from engine.render import load_audio, reverb, FONT_BLACK, YELLOW, RED, SR

W, H, FPS = 1080, 1920, 30


def font(sz): return ImageFont.truetype(FONT_BLACK, sz)


def probe_dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def read_frames(path, ss, dur, speed=1.0):
    """Decode dur*speed seconds of the clip from ss, cover-scaled to slightly over 1080x1920."""
    src_dur = probe_dur(path)
    need = dur * speed
    ss = max(0.0, min(ss, src_dur - need - 0.05)) if src_dur > need else 0.0
    vf = f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", path, "-t", f"{need + 0.2:.3f}", "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    n = int(round(dur * FPS))
    if len(fr) < n:  # hold last frame if the clip is short
        fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr[:n]


def chunks(text, n_words=3):
    ws = text.split()
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= n_words or w[-1] in ".?!,…":
            out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    return out


def draw_caption(img, text, y=1180, size=104, color=(255, 255, 255)):
    d = ImageDraw.Draw(img)
    f = font(size)
    # wrap to width
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > W - 140 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    txt = "\n".join(lines)
    d.multiline_text((W // 2, y), txt, font=f, fill=color, anchor="mm", align="center",
                     stroke_width=10, stroke_fill=(0, 0, 0), spacing=6)


def grade(fr, mode, t, rng):
    x = fr.astype(np.float32) / 255
    if mode == "nightvision":
        g = x.mean(2, keepdims=True); x = np.concatenate([g * 0.85, g * 1.0, g * 0.85], 2)
        x = x * 1.15 - 0.03
    else:  # cold desaturated
        g = x.mean(2, keepdims=True); x = x * 0.7 + g * 0.3
        x[..., 0] *= 0.92; x[..., 2] *= 1.06
        x = np.clip((x - 0.5) * 1.12 + 0.5, 0, 1)
    return x


VIG = None


def vignette():
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        VIG = np.clip(1.15 - 0.55 * r ** 2, 0.25, 1)[..., None].astype(np.float32)
    return VIG


def build(spec, base, out):
    rng = np.random.default_rng(7)
    mode = spec.get("grade", "cold")
    segs = []
    t = 0.0
    for s in spec["segments"]:
        s = dict(s)
        s["clipaudio"] = load_audio(os.path.join(base, s["vo"])) if s.get("vo") else None
        vl = len(s["clipaudio"]) / SR if s["clipaudio"] is not None else 0
        s["vl"] = vl
        s["dur"] = max(s.get("dur", 1.8), vl + 0.25)
        s["start"] = t; t += s["dur"]; segs.append(s)
    end = spec.get("end")
    if end:
        e = dict(end); e.setdefault("dur", 2.2); e["start"] = t; e["end"] = True; t += e["dur"]; segs.append(e)
    total = t
    nF = int(round(total * FPS))

    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                            out + ".v.mp4"], stdin=subprocess.PIPE)
    fi = 0
    for si, s in enumerate(segs):
        n = int(round((s["start"] + s["dur"]) * FPS)) - fi
        clip = s.get("clip")
        shots = s.get("shots") or ([(clip, s.get("ss", 0.0))] if clip else [])
        frames, cutk = None, []
        if shots:
            parts, done = [], 0
            for j, (c, ss) in enumerate(shots):
                m = (n - done) // (len(shots) - j)
                parts.append(read_frames(os.path.join(base, c), ss, m / FPS, s.get("speed", 1.0))); cutk.append(done); done += m
            frames = np.concatenate(parts)
        caps = chunks(s["cap"]) if s.get("cap") else []
        for k in range(n):
            lt = k / FPS; u = k / max(1, n - 1)
            if frames is not None:
                z0, z1 = s.get("zoom", (1.0, 1.08))
                z = z0 + (z1 - z0) * u
                fr = frames[min(k, len(frames) - 1)]
                if abs(z - 1) > 1e-3:
                    im = Image.fromarray(fr)
                    cw, ch = W / z, H / z
                    fx, fy = s.get("focus", (0.5, 0.5))
                    x0 = (W - cw) * fx; y0 = (H - ch) * fy
                    fr = np.asarray(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)))
                # micro shake on stings
                if s.get("sting") and lt < 0.5:
                    a = int(18 * (1 - lt / 0.5))
                    fr = np.roll(fr, (rng.integers(-a, a + 1), rng.integers(-a, a + 1)), (0, 1))
                x = grade(fr, mode, lt, rng)
            else:
                x = np.zeros((H, W, 3), np.float32)
            x *= vignette()
            if s.get("end"): x *= 0.35
            x += rng.normal(0, 0.035, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1).astype(np.float32)  # grain
            if any(0 <= k - ck < 2 for ck in cutk[1:]): x = x * 0.4
            if si > 0 and k < 2: x = x * 0.3 + (0.7 if s.get("flash") else 0.0)  # hard cut punch / white flash
            if s.get("flash") and k < 4: x = x + (4 - k) * 0.18
            img = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))
            # captions
            if caps and s["vl"] > 0:
                p = min(0.999, max(0.0, (lt - 0.05) / max(0.3, s["vl"])))
                ws = [len(c) for c in caps]; acc = np.cumsum(ws) / sum(ws)
                ci = int(np.searchsorted(acc, p, side="right")); ci = min(ci, len(caps) - 1)
                col = YELLOW if s.get("hl") and ci == len(caps) - 1 else (255, 255, 255)
                pop = 1.0 + 0.08 * max(0, 1 - ((lt * FPS) % 1e9) / 3) if False else 1.0
                draw_caption(img, caps[ci].upper(), size=int(104 * pop), color=col)
            elif s.get("cap"):
                draw_caption(img, s["cap"].upper())
            if s.get("end"):
                d = ImageDraw.Draw(img)
                d.multiline_text((W // 2, 900), s["text"], font=font(118), fill=(255, 255, 255), anchor="mm", align="center",
                                 stroke_width=8, stroke_fill=(0, 0, 0), spacing=14)
                if s.get("sub"):
                    f2 = font(62); tw = d.textlength(s["sub"], font=f2)
                    d.rounded_rectangle([W / 2 - tw / 2 - 40, 1180 - 60, W / 2 + tw / 2 + 40, 1180 + 60], 26, fill=(*YELLOW, 255))
                    d.text((W // 2, 1180), s["sub"], font=f2, fill=(0, 0, 0), anchor="mm")
            if s.get("bubble") and lt > s.get("bubble_at", 0.0):
                d = ImageDraw.Draw(img); who, msg = s["bubble"]
                fb = font(58); fw = font(40)
                lines, cur = [], ""
                for w in msg.split():
                    tt2 = (cur + " " + w).strip()
                    if d.textlength(tt2, font=fb) > 720 and cur: lines.append(cur); cur = w
                    else: cur = tt2
                lines.append(cur)
                bw = max(d.textlength(l, font=fb) for l in lines) + 80; bh = 74 * len(lines) + 50
                x0, y0 = 90, 640
                d.text((x0 + 10, y0 - 60), who, font=fw, fill=(220, 220, 220), stroke_width=4, stroke_fill=(0, 0, 0))
                d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 44, fill=(58, 58, 62))
                for li, l in enumerate(lines): d.text((x0 + 40, y0 + 25 + li * 74), l, font=fb, fill=(255, 255, 255))
            if spec.get("hook") and s["start"] + lt < 2.2:
                d = ImageDraw.Draw(img); f3 = font(66); txt = spec["hook"]
                tw = d.textlength(txt, font=f3)
                d.rounded_rectangle([W / 2 - tw / 2 - 36, 300 - 56, W / 2 + tw / 2 + 36, 300 + 56], 22, fill=(*RED, 255))
                d.text((W // 2, 300), txt, font=f3, fill=(255, 255, 255), anchor="mm")
            if spec.get("rec") and not s.get("end"):  # doorbell HUD
                d = ImageDraw.Draw(img); f4 = font(40)
                tt = spec["rec_t0"] + s["start"] + lt
                d.text((60, 120), f"FRONT DOOR   03:{17 + int(tt // 60):02d}:{int(tt % 60):02d}", font=f4, fill=(235, 235, 235))
                if int((s["start"] + lt) * 2) % 2 == 0: d.ellipse([W - 150, 122, W - 116, 156], fill=(*RED, 255))
                d.text((W - 100, 120), "REC", font=f4, fill=(235, 235, 235))
            enc.stdin.write(img.tobytes())
            fi += 1
    enc.stdin.close(); enc.wait()
    mix(spec, segs, total, out + ".a.wav", base)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + ".v.mp4", "-i", out + ".a.wav", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(out + ".v.mp4"); os.remove(out + ".a.wav")
    print(f"{out}: {total:.1f}s")


def mix(spec, segs, total, path, base):
    n = int(total * SR) + SR; t = np.arange(n) / SR; rng = np.random.default_rng(3)
    bed = 0.06 * np.sin(2 * np.pi * 49 * t) + 0.045 * np.sin(2 * np.pi * 49.7 * t) + 0.03 * np.sin(2 * np.pi * 73.4 * t)
    bed += np.convolve(rng.normal(0, 1, n), np.ones(300) / 300, "same") * 0.25
    bed *= np.clip(t / 0.5, 0, 1) * (1 + 0.6 * np.clip(t / total, 0, 1))  # tension rises
    out = np.zeros(n)

    def add(at, s, buf=out):
        i = int(at * SR)
        if i >= n: return
        buf[i:i + len(s)] += s[: n - i]

    wl = int(0.35 * SR); wh = rng.normal(0, 1, wl) * np.sin(np.linspace(0, np.pi, wl)) ** 2
    wh = np.convolve(wh, np.ones(20) / 20, "same") * 0.25
    vo = np.zeros(n)
    for i, s in enumerate(segs):
        if i > 0: add(s["start"] - 0.15, wh)
        if s.get("sting") or s.get("end"):
            tt = np.arange(int(2.2 * SR)) / SR
            st = (sum(np.sin(2 * np.pi * f * tt) for f in (196, 207.7, 277, 415)) * 0.17
                  + rng.normal(0, 0.3, len(tt)) * np.exp(-tt * 14)
                  + 0.6 * np.sin(2 * np.pi * 45 * tt) * np.exp(-tt * 5)) * np.exp(-tt * 1.4)
            add(s["start"], st)
        if s.get("doorbell"):
            tt = np.arange(int(1.6 * SR)) / SR
            ding = 0.25 * np.sin(2 * np.pi * 659 * tt) * np.exp(-tt * 3) * (tt < 0.7) + 0.25 * np.sin(2 * np.pi * 523 * tt) * np.exp(-(tt - 0.7) * 3) * (tt >= 0.7)
            add(s["start"] + s.get("doorbell_at", 0.0), ding)
        c = s.get("clipaudio")
        if c is not None:
            c = c / (np.sqrt(np.mean(c ** 2)) + 1e-9) * 0.17
            if s.get("whisper"): c = reverb(c, 1.4, 0.3, 3) * 1.1
            add(s["start"] + 0.05, c, vo)
    env = np.convolve(np.abs(vo), np.ones(4410) / 4410, "same")
    mixd = out + bed * 0.7 * (1 - 0.6 * np.clip(env * 8, 0, 1)) + vo
    mixd *= np.clip((total - t) / 0.6, 0, 1)
    st = np.stack([mixd, np.roll(mixd, 200)], 1)
    st *= 0.95 / max(1e-9, np.abs(st).max())
    st = st[: int(total * SR)]
    with wave.open(path, "wb") as wv:
        wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((st * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    sp = sys.argv[1]
    build(runpy.run_path(sp)["SPEC"], os.path.dirname(os.path.abspath(sp)), sys.argv[2])
