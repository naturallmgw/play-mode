from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Loading in the background, and scenes that stay or stream', size=15, weight=700, mono=False)
segs = [('fade out', 80, 'mute'), ('LoadSceneAsync: progress 0 \u2192 0.9', 300, 'p'), ('waits: 0.9 means ready', 150, 'a'), ('activate', 70, 'g'), ('fade in', 80, 'mute')]
x = 20
for name, w, col in segs:
    f.rect(x, 52, w, 40, fill=col, stroke=col, op=.18, r=4)
    f.text(x + w / 2, 77, name, size=11, anchor='middle', mono=False)
    x += w + 4
f.text(20, 114, 'allowSceneActivation = false holds the new scene at 0.9 until the bar has filled and the tip has been read.', size=11, fill='mute', mono=False)
# additive
f.text(20, 160, 'Additive scenes', size=12.5, weight=700, mono=False)
f.box(20, 176, 220, 120, 'Core scene', col='p', size=13, sub='player, HUD, systems')
f.text(130, 270, 'loaded once, never unloaded', size=10.5, anchor='middle', fill='mute', mono=False)
for i, (n, st) in enumerate([('Town', 'loaded'), ('Forest', 'loading\u2026'), ('Caves', 'unloaded')]):
    bx = 290 + i * 200
    col = 'w' if st == 'loaded' else ('a' if st != 'unloaded' else 'line')
    f.rect(bx, 176, 180, 120, fill=col, stroke=col, op=.12 if st != 'unloaded' else 0, r=8, dash=None if st != 'unloaded' else '5 4')
    f.text(bx + 90, 226, n, size=13, anchor='middle', weight=700, mono=False)
    f.text(bx + 90, 248, st, size=11, anchor='middle', fill='mute', mono=False)
f.text(290, 320, 'Trigger zones load the next area before you reach it and unload ones far behind.', size=11.5, fill='mute', mono=False)
f.line(20, 344, 880, 344)
f.text(20, 370, 'Objects marked DontDestroyOnLoad (the loader itself, music, save data) survive every Single load.', size=12, fill='mute', mono=False)
f.save('g4-loading')
