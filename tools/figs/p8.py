from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'Let the animation move the body, and let the world move the feet', size=15, weight=700, mono=False)
# left: root motion
f.text(20, 58, 'In place vs root motion', size=12.5, weight=700, mono=False)
rows = [('In place', 'p', ['clip walks on the spot', 'script moves 4 m/s', 'feet slide if the clip\'s', 'stride is 3.5 m/s']),
        ('Root motion', 'a', ['clip moves the root', 'OnAnimatorMove()', 'Move(deltaPosition):', 'feet always match'])]
for i, (n, col, parts) in enumerate(rows):
    y = 76 + i * 128
    f.text(20, y + 14, n, size=12.5, weight=700, fill=col)
    f.rect(20, y + 24, 160, 74, fill=col, stroke=col, op=.1, r=8)
    f.text(32, y + 48, parts[0], size=11, mono=False); f.text(32, y + 66, '+', size=11, fill='mute')
    f.text(32, y + 84, parts[1], size=11, mono=False)
    f.arrow(180, y + 61, 206, y + 61)
    f.rect(210, y + 24, 170, 74, fill='panel', stroke='line', r=8)
    f.text(222, y + 52, parts[2], size=11, mono=False); f.text(222, y + 70, parts[3], size=11, mono=False)
f.text(20, 350, 'Root motion: exact, weighty movement.', size=11, fill='mute', mono=False)
f.text(20, 366, 'In place: snappy, easy to tune in code.', size=11, fill='mute', mono=False)
# right: foot IK on stairs
x0 = 430
f.line(x0 - 20, 46, x0 - 20, 400, stroke='line')
f.text(x0, 58, 'Foot IK on stairs', size=12.5, weight=700, mono=False)
f.path(f'M {x0} 330 L {x0+150} 330 L {x0+150} 290 L {x0+300} 290 L {x0+300} 250 L {x0+440} 250', stroke='ink', sw=2)
# legs
hip = (x0 + 175, 170)
lf = (x0 + 125, 330); rf = (x0 + 220, 290)
f.circle(hip[0], hip[1], 8, fill='p', stroke='p')
f.path(f'M {hip[0]-12} {hip[1]} L {hip[0]-30} {hip[1]+80} L {lf[0]} {lf[1]}', stroke='p', sw=3)
f.path(f'M {hip[0]+12} {hip[1]} L {hip[0]+40} {hip[1]+70} L {rf[0]} {rf[1]}', stroke='p', sw=3)
f.arrow(lf[0], lf[1] - 70, lf[0], lf[1] - 4, stroke='a', sw=1.5); f.text(lf[0] - 8, lf[1] - 76, 'ray', size=10.5, fill='a', anchor='end')
f.arrow(rf[0], rf[1] - 70, rf[0], rf[1] - 4, stroke='a', sw=1.5); f.text(rf[0] + 6, rf[1] - 76, 'ray', size=10.5, fill='a')
f.circle(hip[0], hip[1] - 26, 6, fill='none', stroke='mute', sw=1.5)
f.arrow(hip[0] + 20, hip[1] - 26, hip[0] + 20, hip[1] - 6, stroke='mute')
f.text(hip[0] + 28, hip[1] - 20, 'pelvis lowered so the', size=10.5, fill='mute', mono=False)
f.text(hip[0] + 28, hip[1] - 6, 'lower foot can reach', size=10.5, fill='mute', mono=False)
f.text(x0, 370, 'Each foot: cast a ray down from where the animation put it, then set the IK goal', size=11.5, fill='mute', mono=False)
f.text(x0, 386, 'to the hit point, turned to match the surface. The knees bend by themselves.', size=11.5, fill='mute', mono=False)
f.save('p8-rootmotion')
