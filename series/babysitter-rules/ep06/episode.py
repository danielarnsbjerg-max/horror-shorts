"""Babysitter Rules - Part 6/7. No votes - you hold the door. Reveal: the parents were babysitters."""
BG = "../assets/bg/"
RULES = ["1. Bedtime is 9 PM. No exceptions.", "2. Never open the basement door.",
         "6. If we come home early, don't let us in.", "- written by YOU"]
EPISODE = {
    "part": 6, "parts": 7, "tag": "HOUSE RULES",
    "clock_target": "01:31:00", "vo_dir": "vo",
    "countdown": {"label": "PARENTS HOME IN", "start": 38 * 60 + 40},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "inside": {"bg": BG + "parents_inside.png", "cam": {"zoom": (1.0, 1.25), "x": 0.53, "y": 0.4}},
        "knob": {"bg": BG + "doorknob.png", "cam": {"zoom": (1.0, 1.2), "x": 0.45, "y": 0.4}},
        "kitchen": {"bg": BG + "kitchen.png", "cam": {"zoom": (1.0, 1.12), "x": 0.42}},
        "front": {"bg": BG + "parents_door.png", "cam": {"zoom": (1.0, 1.2), "x": 0.51, "y": 0.4}},
    },
    "beats": [
        {"scene": "inside", "silent": 1.3, "sting": True, "light": 1.5, "cam": {"zoom": (1.35, 1.6), "x": 0.53, "y": 0.12},
         "card": {"type": "title", "text": "THEY WERE\nBABYSITTERS.", "size": 110, "y": 1420, "kicker": "PART 6"}},
        {"scene": "knob", "vo": "00", "text": "*Nobody* chose... so you *hold* the door. With *everything* you have.", "light": 2.0,
         "cam": {"zoom": (1.4, 1.8), "x": 0.6, "y": 0.3}},
        {"scene": "knob", "vo": "01", "text": "The knob stops turning. Then the *mother* speaks. *Calm*. *Sweet*.", "light": 2.0, "pad": 0.5},
        {"scene": "inside", "vo": "02", "text": "\"Look at the *handwriting*, sweetie.\"", "whisper": True, "light": 1.4, "heartbeat": True, "pad": 0.7,
         "cam": {"zoom": (1.5, 2.0), "x": 0.5, "y": 0.15}},
        {"scene": "kitchen", "vo": "03", "text": "You look at the list again. The rules aren't in *her* handwriting. They're in *yours*.", "sting": True, "pad": 0.5,
         "card": {"type": "note", "lines": RULES, "hl": 3}},
        {"scene": "front", "knock": 2, "clock_hit": True, "light": 1.4},
        {"scene": "front", "vo": "04", "text": "Every babysitter who broke a rule... never went *home*. They *became* the *parents*.", "light": 1.4, "heartbeat": True,
         "cam": {"zoom": (1.2, 1.5), "x": 0.51, "y": 0.35}},
        {"scene": "inside", "vo": "05", "text": "And tonight... you've already broken *three*.", "light": 1.4, "sting": True, "pad": 0.8,
         "cam": {"zoom": (1.0, 1.3), "x": 0.53, "y": 0.4}},
        {"scene": "kitchen", "vo": "06", "text": "So what do you do?", "choice": True, "hold": 2.8, "cam": {"zoom": (1.0, 1.08), "x": 0.42}},
    ],
    "choice": {"question": "TEAR UP THE LIST,\nOR OBEY EVERY RULE?", "a": "TEAR IT", "b": "OBEY", "a_at": 0.45, "b_at": 0.85},
    "tail": 0.6,
}
