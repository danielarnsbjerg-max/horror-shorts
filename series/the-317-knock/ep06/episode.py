"""The 3:17 Knock - Part 6/7. No votes - bathroom. Reveal: you are the one who knocks."""
BG = "../assets/bg/"
EPISODE = {
    "part": 6, "parts": 7, "tag": "FLOOR 4",
    "clock_target": "03:31:00", "vo_dir": "vo",
    "countdown": {"before": "IT LEAVES IN", "after": "IT LEAVES IN", "after_secs": 3 * 60},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "mirror": {"bg": BG + "mirror.png", "cam": {"zoom": (1.0, 1.25), "x": 0.62, "y": 0.4}},
        "beam": {"bg": BG + "flashlight.png", "cam": {"zoom": (1.0, 1.25), "x": 0.52, "y": 0.4}},
        "frontdoor": {"bg": BG + "frontdoor.png", "cam": {"zoom": (1.05, 1.2), "x": 0.46}},
    },
    "beats": [
        {"scene": "mirror", "silent": 1.3, "sting": True, "light": 1.4, "cam": {"zoom": (1.7, 2.1), "x": 0.70, "y": 0.2},
         "card": {"type": "title", "text": "LET ME OUT.", "size": 130, "y": 1420, "kicker": "PART 6"}},
        {"scene": "beam", "vo": "00", "text": "*Nobody* chose... so you lock yourself in the *bathroom*.", "light": 1.5,
         "cam": {"zoom": (1.0, 1.3), "x": 0.6, "y": 0.6}},
        {"scene": "mirror", "vo": "01", "text": "Your battery *dies* at three thirty-one. *Three* minutes left. In total *darkness*.", "light": 0.35, "clock_hit": True, "pad": 0.6,
         "char": {"x": 400, "feet": 1730, "s": 1.75, "view": "back", "turn": 0.0, "tremble": 0.4}},
        {"scene": "mirror", "vo": "02", "text": "Then the *mirror* starts to *glow*. Just a little.", "light": 0.9, "heartbeat": True,
         "cam": {"zoom": (1.0, 1.4), "x": 0.66, "y": 0.3}},
        {"scene": "mirror", "vo": "03", "text": "Your reflection... isn't *copying* you anymore.", "light": 1.3, "sting": True, "pad": 0.6,
         "cam": {"zoom": (1.4, 1.9), "x": 0.70, "y": 0.22}},
        {"scene": "mirror", "vo": "04", "text": "\"I'm the *real* you. I've been stuck in here since the night you *moved* *in*.\"", "whisper": True, "light": 1.4, "heartbeat": True, "pad": 0.8,
         "cam": {"zoom": (1.9, 2.3), "x": 0.70, "y": 0.2}},
        {"scene": "frontdoor", "knock": 3},
        {"scene": "frontdoor", "vo": "05", "text": "And every night at *three* *seventeen*... *you're* the one who *knocks*.", "sting": True, "heartbeat": True, "pad": 0.8,
         "char": {"x": 520, "feet": 1690, "s": 1.75, "view": "back", "turn": (0.0, 1.0), "arm": (0.0, 0.7), "expr": "terrified"}},
        {"scene": "mirror", "vo": "06", "text": "So what do you do?", "choice": True, "hold": 2.8, "light": 1.3, "cam": {"zoom": (1.0, 1.08), "x": 0.62, "y": 0.4}},
    ],
    "choice": {"question": "BREAK THE MIRROR,\nOR LET IT OUT?", "a": "BREAK IT", "b": "FREE IT", "a_at": 0.45, "b_at": 0.85},
    "tail": 0.6,
}
