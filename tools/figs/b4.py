from svg import Fig
import math
f = Fig(900, 420)
f.text(20, 28, 'Positions are vectors; how you approach a target decides how it feels', size=15, weight=700, mono=False)
# left: local vs world
f.text(20, 60, 'World axes and local axes', size=12.5, weight=700, mono=False)
ox, oy = 80, 230
f.arrow(ox, oy, ox + 110, oy, stroke='x', sw=2); f.text(ox + 114, oy + 4, 'x', size=12, fill='x')
f.arrow(ox, oy, ox, oy - 110, stroke='y', sw=2); f.text(ox - 4, oy - 116, 'y', size=12, fill='y')
f.arrow(ox, oy, ox - 50, oy + 40, stroke='z', sw=2); f.text(ox - 64, oy + 52, 'z', size=12, fill='z')
f.text(ox - 10, oy + 80, 'world (0, 0, 0)', size=11, fill='mute', mono=False)
cx, cy = 210, 150
a = math.radians(30)
def rot(dx, dy): return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
pts = [rot(-24, -24), rot(24, -24), rot(24, 24), rot(-24, 24)]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z', stroke='p', sw=2)
f.add(f'<path d="M {pts[0][0]:.1f} {pts[0][1]:.1f} L {pts[1][0]:.1f} {pts[1][1]:.1f} L {pts[2][0]:.1f} {pts[2][1]:.1f} L {pts[3][0]:.1f} {pts[3][1]:.1f} Z" fill="var(--p)" fill-opacity=".15"/>')
ex, ey = rot(70, 0); f.arrow(cx, cy, ex, ey, stroke='x', sw=2); f.text(ex + 4, ey + 4, 'right', size=11, fill='x')
ux, uy = rot(0, -70); f.arrow(cx, cy, ux, uy, stroke='y', sw=2); f.text(ux - 10, uy - 6, 'up', size=11, fill='y')
f.line(ox, oy, cx, cy, stroke='mute', dash='4 3')
f.text(120, 200, 'position', size=11, fill='mute')
f.lines(20, 330, ['transform.position: in the world', 'transform.localPosition: from the parent', 'transform.right / up / forward: the object\'s', 'own axes, as world directions'], size=11.5, fill='mute', mono=False)
# right: three approaches graph
gx, gy, gw, gh = 400, 80, 460, 230
f.line(380, 50, 380, 400, stroke='line')
f.text(gx, 60, 'Going from 0 to 10 m: distance covered over time', size=12.5, weight=700, mono=False)
f.line(gx, gy + gh, gx + gw, gy + gh, stroke='mute'); f.line(gx, gy, gx, gy + gh, stroke='mute')
f.text(gx + gw, gy + gh + 18, 'time (s) →', size=10.5, anchor='end', fill='mute')
f.text(gx - 6, gy + 4, '10 m', size=10.5, anchor='end', fill='mute'); f.text(gx - 6, gy + gh, '0', size=10.5, anchor='end', fill='mute')
T = 4.0
def P(t, d): return gx + gw * t / T, gy + gh * (1 - d / 10)
# MoveTowards: constant speed 4 m/s
pts = [P(t / 50 * T, min(10, 4 * t / 50 * T)) for t in range(51)]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='b', sw=2.5)
# Lerp with fraction per frame (exponential)
pts = [P(t / 50 * T, 10 * (1 - math.exp(-2.2 * t / 50 * T))) for t in range(51)]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='a', sw=2.5)
# SmoothDamp critically damped, smooth start
def sd(t, w=2.6): return 10 * (1 - (1 + w * t) * math.exp(-w * t))
pts = [P(t / 50 * T, sd(t / 50 * T)) for t in range(51)]
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='p', sw=2.5)
lx, ly = gx + 215, gy + 120
for i, (n, d, col) in enumerate([('MoveTowards', 'steady speed, hard stop', 'b'), ('SmoothDamp', 'eases in and out, like a spring', 'p'), ('Lerp by a fraction', 'fast start, slows forever', 'a')]):
    y = ly + i * 36
    f.line(lx, y - 4, lx + 22, y - 4, stroke=col, sw=3)
    f.text(lx + 30, y, n, size=11.5, fill=col, weight=700)
    f.text(lx + 30, y + 14, d, size=10.5, fill='mute', mono=False)
f.text(gx, 360, 'Platforms and lifts: MoveTowards.  Doors and cameras: SmoothDamp.', size=12, fill='mute', mono=False)
f.text(gx, 378, 'Lerp(a, b, t) with t going 0 → 1 over a set time gives an exact duration.', size=12, fill='mute', mono=False)
f.save('b4-movement')
