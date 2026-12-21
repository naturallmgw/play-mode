from svg import Fig
import math, random
random.seed(4)
f = Fig(900, 385)
f.text(20, 28, 'Spread decides where bullets go; recoil moves where you aim', size=15, weight=700, mono=False)
# spread cones
f.text(20, 58, 'Spread: a cone around the crosshair', size=12.5, weight=700, mono=False)
for i, (lab, r, col) in enumerate([('aiming', 10, 'w'), ('standing', 26, 'p'), ('running, after 8 shots', 52, 'c')]):
    cx, cy = 70 + i * 120, 150
    f.circle(cx, cy, r, fill='none', stroke=col, sw=2)
    f.line(cx - 5, cy, cx + 5, cy, stroke='ink'); f.line(cx, cy - 5, cx, cy + 5, stroke='ink')
    for k in range(8):
        a = random.random() * 2 * math.pi; d = math.sqrt(random.random()) * r
        f.circle(cx + d * math.cos(a), cy + d * math.sin(a), 2.2, fill=col, stroke=col, sw=1)
    f.text(cx, 230, lab, size=11, anchor='middle', fill=col, mono=False)
f.text(20, 262, 'spread = base (hip or aim) + movement + bloom', size=11.5, fill='mute')
f.text(20, 280, 'bloom grows with each shot and recovers when you stop', size=11, fill='mute', mono=False)
# recoil pattern
x0 = 440
f.line(x0 - 20, 46, x0 - 20, 300, stroke='line')
f.text(x0, 58, 'Recoil: the camera kicks in a pattern', size=12.5, weight=700, mono=False)
pat = [(0, 0), (0, 14), (2, 28), (-2, 41), (-6, 53), (-10, 63), (-6, 72), (2, 80), (10, 86), (16, 91), (12, 95)]
bx, by = x0 + 110, 270
pts = [(bx + x * 3, by - y * 2.1) for x, y in pat]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='c', sw=1.5, dash='3 3')
for i, (x, y) in enumerate(pts):
    f.circle(x, y, 4, fill='c', stroke='c', sw=1)
    if i in (1, 5, 10): f.text(x + 8, y + 4, f'shot {i}', size=10.5, fill='mute')
f.text(x0 + 200, 110, 'Each shot nudges the view by the next step:', size=11, fill='mute', mono=False)
f.text(x0 + 200, 126, 'up, then left, then right.', size=11, fill='mute', mono=False)
f.text(x0 + 200, 150, 'The same every time, so players', size=11, fill='mute', mono=False)
f.text(x0 + 200, 166, 'learn to pull the mouse against it.', size=11, fill='mute', mono=False)
f.text(x0 + 200, 196, 'Stop firing: the view eases back.', size=11, fill='w', mono=False)
f.line(20, 318, 880, 318)
f.text(20, 344, 'Aiming down sights moves the gun so its sights sit on the centre of the screen, narrows the field of view', size=12, fill='mute', mono=False)
f.text(20, 362, 'to zoom in, lowers mouse sensitivity to match, and tightens the spread.', size=12, fill='mute', mono=False)
f.save('c4-recoil')
