from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A save is a snapshot of what matters, written as text', size=15, weight=700, mono=False)
f.rect(20, 48, 360, 300, fill='panel', stroke='line', op=1, r=6)
js = ['{', '  "version": 2,', '  "scene": "Level2",', '  "savedAt": "2026-12-21 18:04",', '  "player": {', '    "position": {"x":12.4,"y":0,"z":-3.1},', '    "yaw": 90.0,', '    "health": 64.0', '  },', '  "collected": [', '    "a3f1\u2026", "77c9\u2026"', '  ]', '}']
for i, l in enumerate(js): f.text(34, 72 + i * 21, l, size=11.5)
f.text(20, 372, 'save_0.json in Application.persistentDataPath', size=11, fill='mute')
# flow
x = 420
f.text(x, 60, 'Saving', size=12.5, weight=700, mono=False)
steps = ['gather state', 'to JSON', 'write .tmp file', 'swap it in']
for i, s in enumerate(steps):
    f.box(x + i * 118, 74, 110, 46, s, col='p', size=11.5)
    if i < 3: f.arrow(x + i * 118 + 110, 97, x + i * 118 + 117, 97)
f.text(x, 150, 'Writing a temporary file first means a crash mid-save', size=11, fill='mute', mono=False)
f.text(x, 166, 'never leaves a half-written save behind.', size=11, fill='mute', mono=False)
f.text(x, 210, 'Loading', size=12.5, weight=700, mono=False)
steps = ['read JSON', 'upgrade old', 'load scene', 'apply state']
for i, s in enumerate(steps):
    f.box(x + i * 118, 224, 110, 46, s, col='w', size=11.5)
    if i < 3: f.arrow(x + i * 118 + 110, 247, x + i * 118 + 117, 247)
f.text(x, 300, 'Pickups have a stable id. Anything whose id is in', size=11, fill='mute', mono=False)
f.text(x, 316, '"collected" removes itself when the scene loads.', size=11, fill='mute', mono=False)
f.save('g6-saving')
