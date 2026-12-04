"""Babysitter Rules - Part 5/7. No votes - you hide with the kids. Rule 9."""
BG = "../assets/bg/"
RULES = ["7. Count the kids every hour. It's always two.", "8. If you ever see us inside the house... RUN.",
         "9. THEY ARE NOT OUR MOM AND DAD."]
EPISODE = {
    "part": 5, "parts": 7, "tag": "HOUSE RULES",
    "clock_target": "01:25:00", "vo_dir": "vo",
    "countdown": {"label": "PARENTS HOME IN", "start": 44 * 60 + 40},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "knob": {"bg": BG + "doorknob.png", "cam": {"zoom": (1.0, 1.2), "x": 0.45, "y": 0.4}},
        "eyes": {"bg": BG + "eyes_dark.png", "cam": {"zoom": (1.2, 1.4), "x": 0.5, "y": 0.42}},
        "inside": {"bg": BG + "parents_inside.png", "cam": {"zoom": (1.0, 1.25), "x": 0.53, "y": 0.4}},
        "kids": {"bg": BG + "kids_two.png", "cam": {"zoom": (1.0, 1.2), "x": 0.5, "y": 0.42}},
    },
    "beats": [
        {"scene": "knob", "silent": 1.3, "sting": True, "light": 1.6, "cam": {"zoom": (1.5, 1.8), "x": 0.38, "y": 0.2},
         "card": {"type": "title", "text": "NOT YOUR\nKIDS.", "size": 125, "y": 1420, "kicker": "PART 5"}},
        {"scene": "kids", "vo": "00", "text": "*Nobody* chose... so you *hide*. With the kids. In the *dark*.", "light": 1.2,
         "char": {"x": 330, "feet": 1720, "s": 1.75, "expr": "scared", "tremble": 0.3}},
        {"scene": "inside", "vo": "01", "text": "The footsteps reach the top of the stairs. Then they *stop*. Right outside the *door*.", "light": 1.3, "heartbeat": True,
         "cam": {"zoom": (1.2, 1.6), "x": 0.53, "y": 0.2}},
        {"scene": "knob", "vo": "02", "text": "The little girl takes your hand. Her fingers are *ice* *cold*.", "light": 1.5,
         "cam": {"zoom": (1.3, 1.7), "x": 0.38, "y": 0.22}},
        {"scene": "kids", "vo": "03", "text": "She points at the wall. There's a *ninth* rule. Written in *crayon*.", "light": 1.2,
         "card": {"type": "note", "title": "ON THE WALL", "lines": RULES, "show": (1, 3)}},
        {"scene": "kids", "vo": "04", "text": "Rule *nine*. They are *not* our mom and dad.", "light": 1.2, "sting": True, "pad": 0.7,
         "card": {"type": "note", "title": "ON THE WALL", "lines": RULES, "hl": 2}},
        {"scene": "knob", "knock": 2, "clock_hit": True, "light": 2.1, "cam": {"zoom": (1.4, 1.8), "x": 0.6, "y": 0.3}},
        {"scene": "knob", "vo": "05", "text": "Then the *doorknob* starts to *turn*.", "light": 2.1, "heartbeat": True,
         "cam": {"zoom": (1.6, 2.0), "x": 0.6, "y": 0.28}},
        {"scene": "eyes", "vo": "06", "text": "\"It's okay. We're not *your* *kids* either.\"", "whisper": True, "light": 2.4, "sting": True, "heartbeat": True, "pad": 0.9,
         "cam": {"zoom": (1.4, 1.8), "x": 0.32, "y": 0.38}},
        {"scene": "knob", "vo": "07", "text": "So what do you do?", "choice": True, "hold": 2.8, "light": 1.5, "cam": {"zoom": (1.0, 1.08), "x": 0.45, "y": 0.4}},
    ],
    "choice": {"question": "OPEN THE WINDOW,\nOR HOLD THE DOOR?", "a": "WINDOW", "b": "DOOR", "a_at": 0.4, "b_at": 0.85},
    "tail": 0.6,
}
