from svg import Fig
import math
f = Fig(900, 420)
f.text(20, 28, 'Guards fill an awareness meter from what they see and hear', size=15, weight=700, mono=False)
gx, gy = 150, 250
def wedge(r, a, col, op):
    p1 = (gx + r * math.sin(math.radians(-a)), gy - r * math.cos(math.radians(-a)))
    p2 = (gx + r * math.sin(math.radians(a)), gy - r * math.cos(math.radians(a)))
    d = f'M {gx} {gy} L {p1[0]:.1f} {p1[1]:.1f} A {r} {r} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z'
    f.add(f'<path d="{d}" fill="var(--{col})" fill-opacity="{op}" stroke="var(--{col})" stroke-width="1.2"/>')
wedge(170, 60, 'a', .10)
wedge(170, 20, 'a', .22)
f.circle(gx, gy, 12, fill='c', stroke='c')
f.text(gx, gy + 32, 'guard', size=11, anchor='middle', fill='mute', mono=False)
f.text(gx, 70, 'centre of view: notices fast', size=10.5, anchor='middle', fill='a', mono=False)
f.text(gx + 150, 150, 'edge: slowly', size=10.5, fill='a', mono=False)
# noises
f.circle(420, 120, 40, stroke='p', fill='none'); f.circle(420, 120, 4, fill='p', stroke='p')
f.text(420, 178, 'footstep: small radius', size=10.5, anchor='middle', fill='p', mono=False)
f.circle(330, 318, 62, stroke='bad', fill='none', sw=1.5); f.circle(330, 318, 5, fill='bad', stroke='bad')
f.text(330, 402, 'gunshot: big radius, halved through walls', size=10.5, anchor='middle', fill='bad', mono=False)
# meter
mx, my, mw = 520, 80, 340
f.text(mx, my - 12, 'Awareness', size=12.5, weight=700, mono=False)
f.rect(mx, my, mw, 22, stroke='line', r=4)
f.rect(mx, my, mw * .3, 22, fill='w', stroke='none', op=.25, r=4)
f.rect(mx + mw * .3, my, mw * .7, 22, fill='a', stroke='none', op=.25, r=0)
f.line(mx + mw * .3, my - 4, mx + mw * .3, my + 26, stroke='a', sw=2)
f.line(mx + mw - 1, my - 4, mx + mw - 1, my + 26, stroke='bad', sw=2)
f.text(mx, my + 42, '0 calm', size=10.5, fill='mute', mono=False)
f.text(mx + mw * .3, my + 42, '0.3 suspicious', size=10.5, anchor='middle', fill='a', mono=False)
f.text(mx + mw, my + 42, '1 alert', size=10.5, anchor='end', fill='bad', mono=False)
# states
sy = 180
names = [('Patrol', 'w'), ('Suspicious', 'a'), ('Investigate', 'a'), ('Search', 'a'), ('Combat', 'c')]
for i, (n, col) in enumerate(names[:4]):
    x = 520 + (i % 2) * 175; y = sy + (i // 2) * 62
    f.box(x, y, 160, 42, n, col=col, size=12)
f.box(520, sy + 124, 335, 42, 'Combat: shoot, call nearby guards', col='c', size=12)
f.arrow(680, sy + 21, 693, sy + 21)
f.arrow(775, sy + 44, 685, sy + 62)
f.arrow(680, sy + 83, 693, sy + 83)
f.path(f'M 856 {sy+83} C 892 {sy+83}, 892 {sy-24}, 600 {sy-4}', stroke='mute', dash='4 4', arrow=True)
f.text(700, sy - 14, 'gave up searching', size=10, fill='mute', mono=False)
f.text(520, sy + 190, 'Awareness reaching 1 jumps to Combat from any state.', size=11, fill='mute', mono=False)
f.save('a3-senses')
