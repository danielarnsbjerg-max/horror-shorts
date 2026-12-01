"""Floor 13 1/2 - Part 3/7. Audience said ROOM. Arc: room 13 1/2."""
BG = "../assets/bg/"
BOOK = ["1961  -  M. Abbott", "1979  -  R. Klein", "1998  -  T. Osei", "2026  -  YOU"]
EPISODE = {
    "part": 3, "parts": 7, "tag": "ROOM 13½",
    "clock_target": "00:13:00", "vo_dir": "vo",
    "countdown": {"label": "OXYGEN", "percent": 64, "rate": 0.3},
    "handle": "@midnightstories2255",
    "grade": "accent",
    "scenes": {
        "wardrobe": {"bg": BG + "wardrobe.png", "cam": {"zoom": (1.0, 1.25), "x": 0.6, "y": 0.4}},
        "doors": {"bg": BG + "hall_doors.png", "cam": {"zoom": (1.0, 1.3), "x": 0.5}, "flicker": True},
        "room": {"bg": BG + "hotel_room.png", "cam": {"zoom": (1.0, 1.15), "x": 0.45, "y": 0.5}},
        "longarm": {"bg": BG + "longarm.png", "cam": {"zoom": (1.0, 1.2), "x": 0.36, "y": 0.45}},
    },
    "beats": [
        {"scene": "wardrobe", "silent": 1.3, "sting": True, "light": 1.5, "cam": {"zoom": (1.8, 2.2), "x": 0.61, "y": 0.3},
         "card": {"type": "title", "text": "SOMETHING'S\nINSIDE.", "size": 115, "y": 1420, "kicker": "PART 3"}},
        {"scene": "doors", "vo": "00", "text": "Most of you said *ROOM*. So you step through the *nearest* door.",
         "char": {"x": 540, "feet": 1730, "s": 1.8, "view": "back", "turn": 0.0, "walk": 1.0}},
        {"scene": "room", "vo": "01", "text": "It's a hotel room. The lamp is *on*. And the air... is easier to *breathe*.",
         "char": {"x": 560, "feet": 1700, "s": 1.7, "expr": "neutral"}},
        {"scene": "room", "vo": "02", "text": "On the desk, there's an old *guest* *book*.", "cam": {"zoom": (1.1, 1.4), "x": 0.12, "y": 0.5}},
        {"scene": "room", "vo": "03", "text": "Every name is *crossed* *out*. The last one is *yours*. In *your* *handwriting*.", "heartbeat": True, "pad": 0.6,
         "card": {"type": "note", "title": "GUEST BOOK", "lines": BOOK, "hl": 3}},
        {"scene": "room", "vo": "04", "text": "Then the door *clicks* shut behind you.", "sting": True,
         "char": {"x": 560, "feet": 1700, "s": 1.7, "view": "back", "turn": (0.0, 1.0), "expr": "scared", "tremble": 0.3}},
        {"scene": "longarm", "vo": "05", "text": "But the thing in the hallway... *never* *closes* doors.", "light": 1.7, "heartbeat": True, "pad": 0.7},
        {"scene": "room", "light": 1.7, "knock": 3, "clock_hit": True, "cam": {"zoom": (1.3, 1.6), "x": 0.9, "y": 0.45}},
        {"scene": "wardrobe", "vo": "06", "text": "Something *knocks*. From *inside* the wardrobe.", "light": 1.3, "heartbeat": True,
         "cam": {"zoom": (1.2, 1.6), "x": 0.6, "y": 0.4}},
        {"scene": "room", "vo": "07", "text": "And the *phone* on the nightstand starts to *ring*.", "pad": 0.6,
         "cam": {"zoom": (1.3, 1.8), "x": 0.66, "y": 0.42}},
        {"scene": "room", "ring": 2, "card": {"type": "call", "name": "FRONT DESK"}},
        {"scene": "wardrobe", "vo": "08", "text": "So what do you do?", "choice": True, "hold": 2.8, "light": 1.3, "cam": {"zoom": (1.0, 1.08), "x": 0.6, "y": 0.4}},
    ],
    "choice": {"question": "THE WARDROBE,\nOR THE PHONE?", "a": "WARDROBE", "b": "PHONE", "a_at": 0.45, "b_at": 0.85},
    "tail": 0.6,
}
