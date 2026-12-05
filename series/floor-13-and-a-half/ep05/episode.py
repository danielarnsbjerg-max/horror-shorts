"""Floor 13 1/2 - Part 5/7. No votes. Arc: the elevator comes back."""
BG = "../assets/bg/"
EPISODE = {
    "part": 5, "parts": 7, "tag": "FLOOR 13½",
    "clock_target": "00:24:00", "vo_dir": "vo",
    "countdown": {"label": "OXYGEN", "percent": 34, "rate": 0.25},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "guests": {"bg": BG + "guests.png", "cam": {"zoom": (1.0, 1.2), "x": 0.5, "y": 0.45}},
        "longarm": {"bg": BG + "longarm.png", "cam": {"zoom": (1.0, 1.2), "x": 0.5, "y": 0.4}},
        "elevator": {"bg": BG + "elevator.png", "cam": {"zoom": (1.0, 1.12), "x": 0.5}, "flicker": True},
    },
    "beats": [
        {"scene": "guests", "silent": 1.3, "sting": True, "light": 1.3, "cam": {"zoom": (1.6, 1.9), "x": 0.12, "y": 0.3},
         "card": {"type": "title", "text": "THEY'RE\nCOMING.", "size": 125, "y": 1420, "kicker": "PART 5"}},
        {"scene": "guests", "vo": "00", "text": "*Nobody* chose... so the *guests* decide for you. One by one, they *step* *out* of their doorways.", "heartbeat": True,
         "cam": {"zoom": (1.0, 1.5), "x": 0.5, "y": 0.45}},
        {"scene": "elevator", "vo": "01", "text": "Then... a sound you *know*. *Ding*.", "sting": True, "pad": 0.6},
        {"scene": "elevator", "vo": "02", "text": "At the end of the hall, the *elevator* is back. The display says *fourteen*. A way *out*.",
         "card": {"type": "display", "text": "14"}},
        {"scene": "longarm", "vo": "03", "text": "But the *long* *arm* is holding its doors open. *Waiting* for you.", "light": 1.7, "heartbeat": True,
         "cam": {"zoom": (1.0, 1.15), "x": (0.36, 0.76), "y": 0.4}},
        {"scene": "guests", "knock": 2, "clock_hit": True, "cam": {"zoom": (1.3, 1.6), "x": 0.88, "y": 0.3}},
        {"scene": "guests", "vo": "04", "text": "And your oxygen is at *thirty* *percent*.", "heartbeat": True, "pad": 0.7,
         "char": {"x": 540, "feet": 1730, "s": 1.75, "view": "back", "turn": (0.0, 0.8), "expr": "terrified", "tremble": 0.4}},
        {"scene": "longarm", "vo": "05", "text": "So what do you do?", "choice": True, "hold": 2.8, "light": 1.6, "cam": {"zoom": (1.0, 1.08), "x": 0.5, "y": 0.4}},
    ],
    "choice": {"question": "TAKE THE ELEVATOR,\nOR FIND THE STAIRS?", "a": "ELEVATOR", "b": "STAIRS", "a_at": 0.45, "b_at": 0.85},
    "tail": 0.6,
}
