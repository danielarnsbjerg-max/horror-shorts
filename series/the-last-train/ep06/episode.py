"""The Last Train - Part 6/7. No votes - you stay on. The conductor is you."""
BG = "../assets/bg/"
EPISODE = {
    "part": 6, "parts": 7, "tag": "LAST STATION",
    "clock_target": "02:13:00", "vo_dir": "vo",
    "countdown": {"label": "NEXT STOP IN", "start": 99 * 60 + 59},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "conductor": {"bg": BG + "conductor.png", "cam": {"zoom": (1.0, 1.2), "x": 0.46, "y": 0.4}, "flicker": True},
        "crowd": {"bg": BG + "crowd.png", "cam": {"zoom": (1.0, 1.2), "x": 0.5, "y": 0.45}},
        "train": {"bg": BG + "train_empty.png", "cam": {"zoom": (1.0, 1.15), "x": 0.5}, "flicker": True},
        "seat": {"bg": BG + "double_seat.png", "cam": {"zoom": (1.0, 1.2), "x": 0.55, "y": 0.4}, "flicker": True},
    },
    "beats": [
        {"scene": "conductor", "silent": 1.3, "sting": True, "light": 1.4, "cam": {"zoom": (1.8, 2.2), "x": 0.48, "y": 0.12},
         "card": {"type": "title", "text": "HE HAS\nYOUR FACE.", "size": 120, "y": 1420, "kicker": "PART 6"}},
        {"scene": "crowd", "vo": "00", "text": "*Nobody* chose... so you stay on. The doors close on a *thousand* faces just like *yours*.",
         "cam": {"zoom": (1.6, 1.0), "x": 0.5, "y": 0.42}},
        {"scene": "train", "vo": "01", "text": "The train speeds into the *dark*. No more *stations*.", "clock_hit": True, "flicker": "hard",
         "char": {"x": 540, "feet": 1700, "s": 1.7, "view": "back", "turn": 0.0, "tremble": 0.3}},
        {"scene": "conductor", "vo": "02", "text": "Then the conductor sits down next to you... and takes off his *cap*.", "heartbeat": True,
         "cam": {"zoom": (1.0, 1.6), "x": 0.48, "y": (0.5, 0.12)}},
        {"scene": "seat", "vo": "03", "text": "Under it... is *your* *face*. *Older*. *Tired*.", "sting": True, "pad": 0.6,
         "cam": {"zoom": (1.8, 2.2), "x": 0.55, "y": 0.24}},
        {"scene": "seat", "vo": "04", "text": "\"Someone has to *drive* the last train. I've done it for *forty* *years*.\"", "whisper": True, "heartbeat": True, "pad": 0.8,
         "cam": {"zoom": (2.1, 2.5), "x": 0.55, "y": 0.24}},
        {"scene": "conductor", "vo": "05", "text": "He holds out the *keys*.", "pad": 0.8, "cam": {"zoom": (1.4, 1.8), "x": 0.38, "y": 0.35}},
        {"scene": "train", "vo": "06", "text": "So what do you do?", "choice": True, "hold": 2.8, "cam": {"zoom": (1.0, 1.08), "x": 0.5}},
    ],
    "choice": {"question": "TAKE THE KEYS,\nOR PULL THE BRAKE?", "a": "KEYS", "b": "BRAKE", "a_at": 0.45, "b_at": 0.85},
    "tail": 0.6,
}
