SPEC = {
  "grade": "cold",
  "hook": "3:00 AM",
  "segments": [
    {"shots": [("clips/1.mp4", 0.0), ("clips/1.mp4", 2.2)], "vo": "vo/1.mp3", "cap": "It's 3 AM. Mom is calling you from the kitchen.", "zoom": (1.0, 1.1)},
    {"clip": "clips/1.mp4", "ss": 3.3, "vo": "vo/2.mp3", "cap": "You start walking down.", "zoom": (1.0, 1.15)},
    {"shots": [("clips/2.mp4", 0.0), ("clips/2.mp4", 2.0)], "vo": "vo/3.mp3", "cap": "Then your phone lights up. A text... from Mom.", "zoom": (1.0, 1.12)},
    {"clip": "clips/2.mp4", "ss": 3.0, "vo": "vo/4.mp3", "whisper": True, "bubble": ("Mom", "Don't come down. I hear it too."), "zoom": (1.1, 1.2), "dur": 2.8, "hl": True},
    {"clip": "clips/1.mp4", "ss": 4.0, "vo": "vo/5.mp3", "cap": "Downstairs, it says your name again.", "zoom": (1.15, 1.45), "focus": (0.5, 0.75)},
    {"clip": "clips/3.mp4", "ss": 1.8, "vo": "vo/6.mp3", "cap": "So who is in the kitchen?", "sting": True, "zoom": (1.05, 1.25), "hl": True, "dur": 2.4},
  ],
  "end": {"clip": "clips/3.mp4", "ss": 4.2, "text": "WHO'S IN\nTHE KITCHEN?", "sub": "COMMENT YOUR GUESS", "dur": 2.4},
}
