from svg import Fig
f = Fig(900, 450)
f.text(20, 28, 'Aim with the camera, shoot from the muzzle, damage through an interface', size=15, weight=700, mono=False)
f.text(20, 60, 'Two rays per shot (seen from the side)', size=13, weight=700, mono=False)
# camera
f.rect(30, 120, 34, 24, fill='g', stroke='g', op=.35, r=5); f.text(26, 165, 'camera', size=11.5, fill='g', mono=False)
# player and gun
f.circle(150, 150, 14, fill='p', stroke='p'); f.rect(140, 166, 22, 70, fill='p', stroke='p', op=.3, r=8)
f.rect(158, 176, 60, 9, fill='c', stroke='c', op=.6, r=2); f.circle(219, 180, 4, fill='a', stroke='a')
f.text(196, 206, 'muzzle', size=11.5, fill='a', mono=False)
# wall target
f.rect(560, 80, 26, 200, fill='dim', stroke='line', op=.25, r=4)
f.circle(560, 150, 6, fill='bad', stroke='bad')
f.text(500, 76, 'hit point', size=11.5, fill='bad', mono=False)
# ray 1 camera -> crosshair point
f.line(64, 132, 556, 150, stroke='g', sw=1.8, dash='7 5'); f.text(250, 126, '1. camera ray: what the crosshair is on', size=11.5, fill='g', mono=False)
# ray 2 muzzle -> hit point
f.arrow(220, 180, 553, 152, stroke='a', sw=2.2); f.text(270, 196, '2. muzzle ray: toward that point', size=11.5, fill='a', mono=False)
f.text(20, 300, 'Ray 1 decides where you aimed. Ray 2 checks nothing blocks', size=12.5, fill='mute', mono=False)
f.text(20, 318, 'the gun (a wall at your shoulder) and is what you draw as a tracer.', size=12.5, fill='mute', mono=False)
# damage flow
x0 = 620
f.line(x0 - 16, 50, x0 - 16, 420, stroke='line')
f.text(x0, 60, 'What a hit does', size=13, weight=700, mono=False)
steps = [('Gun', 'finds IDamageable on', 'the collider\'s parents', 'c'), ('IDamageable', 'TakeDamage(info)', 'any class can be one', 'g'), ('Health', 'subtracts, raises', 'Damaged and Died', 'ok'), ('Listeners', 'HUD, AI, sounds,', 'effects react', 'b')]
for i, (a, b, c_, col) in enumerate(steps):
    y = 76 + i * 86
    f.rect(x0, y, 250, 64, fill=col, stroke=col, op=.13, r=8)
    f.text(x0 + 14, y + 22, a, size=13.5, weight=700)
    f.text(x0 + 14, y + 40, b, size=11.5, fill='mute', mono=False)
    f.text(x0 + 14, y + 55, c_, size=11.5, fill='mute', mono=False)
    if i < 3: f.arrow(x0 + 125, y + 64, x0 + 125, y + 84)
# falloff graph bottom-left
gx, gy, gw, gh = 60, 360, 460, 60
f.text(20, 350, 'Damage over distance', size=12.5, weight=700, mono=False)
f.line(gx, gy + gh, gx + gw, gy + gh, stroke='mute'); f.line(gx, gy, gx, gy + gh, stroke='mute')
f.path(f'M {gx} {gy} L {gx + 160} {gy} L {gx + 340} {gy + 40} L {gx + gw} {gy + 40}', stroke='c', sw=2.5)
f.text(gx + 160, gy + gh + 16, 'falloff start', size=10.5, anchor='middle', fill='mute', mono=False)
f.text(gx + 340, gy + gh + 16, 'falloff end', size=10.5, anchor='middle', fill='mute', mono=False)
f.text(gx + gw + 6, gy + 44, '40%', size=10.5, fill='mute')
f.text(gx - 36, gy + 6, '100%', size=10.5, fill='mute')
f.save('c2-shooting')
