SPEC = {
  "grade": "nightvision",
  "rec": True, "rec_t0": 4,
  "hook": "WATCH THE LEFT SIDE",
  "segments": [
    {"shots": [("clips/1.mp4", 0.0), ("clips/1.mp4", 1.6)], "vo": "vo/1.mp3", "cap": "Your doorbell camera recorded this at 3:17 AM.", "zoom": (1.1, 1.15)},
    {"clip": "clips/1.mp4", "ss": 1.8, "vo": "vo/2.mp3", "cap": "Nobody rang. Watch the left side.", "zoom": (1.15, 1.4), "focus": (0.0, 0.6), "hl": True},
    {"clip": "clips/1.mp4", "ss": 3.2, "vo": "vo/3.mp3", "cap": "It knows exactly where the camera is.", "zoom": (1.1, 1.2), "sting": True},
    {"clip": "clips/2.mp4", "ss": 0.0, "vo": "vo/4.mp3", "cap": "And it's been there every night this week.", "zoom": (2.1, 2.2), "focus": (0.5, 0.1)},
    {"clip": "clips/2.mp4", "ss": 2.4, "vo": "vo/5.mp3", "cap": "Tonight... it rang.", "whisper": True, "doorbell": True, "doorbell_at": 1.3, "zoom": (1.9, 1.5), "focus": (0.5, 0.2), "dur": 2.8, "hl": True},
  ],
  "end": {"clip": "clips/2.mp4", "ss": 4.3, "zoom": (1.2, 1.25), "focus": (0.5, 0.3), "text": "WOULD YOU\nOPEN THE DOOR?", "sub": "YES OR NO?", "dur": 2.4},
}
