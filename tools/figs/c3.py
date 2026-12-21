from svg import Fig
import math
f = Fig(900, 385)
f.text(20, 28, 'Projectiles travel, fall and explode; you can see them coming', size=15, weight=700, mono=False)
# left: sweep
f.text(20, 58, 'A fast rocket: check the whole step', size=12.5, weight=700, mono=False)
f.rect(220, 80, 14, 120, fill='line', stroke='line', op=1, r=2); f.text(227, 216, 'thin wall', size=10.5, anchor='middle', fill='mute', mono=False)
for i, x in enumerate([60, 160, 300]):
    f.circle(x, 140, 9, fill='c' if i < 2 else 'none', stroke='c', sw=2)
    f.text(x, 120, f'step {i}', size=10.5, anchor='middle', fill='mute')
f.line(160, 140, 300, 140, stroke='c', dash='4 3')
f.text(20, 236, 'Positions alone: step 1 is in front, step 2 behind.', size=11, fill='mute', mono=False)
f.text(20, 252, 'A SphereCast from step 1 to step 2 finds the wall.', size=11, fill='c', mono=False)
# middle: arc
x0 = 360
f.line(x0 - 14, 46, x0 - 14, 300, stroke='line')
f.text(x0, 58, 'A grenade\'s arc, drawn before throwing', size=12.5, weight=700, mono=False)
pts = []
vx, vy, g = 150, 210, 300
for i in range(0, 26):
    t = i * 0.05
    x = x0 + 30 + vx * t; y = 250 - (vy * t - 0.5 * g * t * t)
    if y > 250: break
    pts.append((x, y))
f.line(x0, 250, x0 + 270, 250, stroke='ink', sw=2)
for (x, y) in pts: f.circle(x, y, 2.5, fill='a', stroke='a', sw=1)
f.circle(pts[-1][0], 250, 10, fill='none', stroke='a', sw=2)
f.text(x0 + 30, 268, 'p = start + v·t + ½·g·t²', size=11.5, fill='a')
f.text(x0 + 30, 284, 'a ray between dots finds where it lands', size=10.5, fill='mute', mono=False)
# right: blast
x1 = 660
f.line(x1 - 14, 46, x1 - 14, 300, stroke='line')
f.text(x1, 58, 'Blast: falloff and cover', size=12.5, weight=700, mono=False)
cx, cy = x1 + 96, 160
for r, op in [(86, .06), (58, .1), (30, .16)]:
    f.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--c)" fill-opacity="{op}" stroke="var(--c)" stroke-opacity=".4"/>')
f.circle(cx, cy, 6, fill='c', stroke='c')
f.circle(cx + 22, cy - 18, 7, fill='p', stroke='p'); f.text(cx + 32, cy - 22, '100%', size=10, fill='p')
f.circle(cx - 70, cy + 30, 7, fill='p', stroke='p'); f.text(cx - 96, cy + 52, '25%', size=10, fill='p')
f.rect(cx + 44, cy + 10, 8, 50, fill='ink', stroke='ink', op=1, r=1)
f.circle(cx + 70, cy + 40, 7, fill='none', stroke='p', sw=2); f.text(x1, cy + 108, 'hollow: behind cover, no damage', size=10.5, fill='mute', mono=False)
f.line(20, 318, 880, 318)
f.text(20, 344, 'Hitscan (lesson 3-2) hits the instant you fire. Projectiles exist for a while: rockets, arrows, grenades and slow plasma', size=12, fill='mute', mono=False)
f.text(20, 362, 'bolts can be dodged, can arc over walls and can bounce, so players read and react to them.', size=12, fill='mute', mono=False)
f.save('c3-projectiles')
