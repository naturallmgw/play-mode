from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'A car is a Rigidbody on four WheelColliders', size=15, weight=700, mono=False)
# top-down car
cx, cy = 200, 200
f.rect(cx-60, cy-120, 120, 240, fill='p', stroke='p', op=.12, r=26)
wheels = [(-70,-80,'front: steer'),(70,-80,''),(-70,80,'rear: drive'),(70,80,'')]
for dx,dy,lab in wheels:
    f.rect(cx+dx-12, cy+dy-24, 24, 48, fill='ink', stroke='ink', op=.75, r=5)
# steering angle on front wheels
for dx in (-70,70):
    f.add(f'<path d="M{cx+dx} {cy-80} L{cx+dx+25} {cy-125}" stroke="var(--c)" stroke-width="2" fill="none"/>')
f.text(cx-160, cy-80, 'steerAngle', size=11, fill='c')
f.text(cx-170, cy+140, 'motorTorque', size=11, fill='w')
f.arrow(cx-70, cy+150, cx-70, cy+110, stroke='w')
f.arrow(cx+70, cy+150, cx+70, cy+110, stroke='w')
f.circle(cx, cy+15, 7, fill='bad', stroke='bad')
f.line(cx+8, cy+15, cx+86, cy+15, stroke='bad', dash='3 3')
f.text(cx+90, cy+20, 'centre of mass', size=11, fill='bad', mono=False)
f.text(cx+90, cy+36, '(low and central)', size=10.5, fill='mute', mono=False)
f.arrow(cx, cy-120, cx, cy-150, stroke='mute')
f.text(cx+6, cy-140, 'forward', size=10.5, fill='mute', mono=False)
# friction curve
gx, gy, w, h = 440, 290, 420, 190
f.text(gx, 70, 'Tyre grip against slip (a WheelFrictionCurve)', size=13, weight=700, mono=False)
f.line(gx, gy, gx+w, gy, stroke='ink'); f.line(gx, gy, gx, gy-h, stroke='ink')
f.text(gx+w, gy+18, 'slip', size=11, anchor='end', fill='mute', mono=False)
f.text(gx-8, gy-h+5, 'grip', size=11, anchor='end', fill='mute', mono=False)
pts = f'M{gx} {gy} C {gx+60} {gy-200} {gx+100} {gy-170} {gx+120} {gy-160} S {gx+200} {gy-115} {gx+260} {gy-110} L {gx+w-10} {gy-110}'
f.add(f'<path d="{pts}" stroke="var(--a)" stroke-width="2.5" fill="none"/>')
f.circle(gx+105, gy-166, 5, fill='a', stroke='a')
f.text(gx+115, gy-172, 'extremum: most grip', size=11, fill='a', mono=False)
f.circle(gx+260, gy-110, 5, fill='a', stroke='a')
f.text(gx+268, gy-120, 'asymptote: sliding', size=11, fill='a', mono=False)
f.text(gx+10, gy+40, 'Past the peak, more slip gives less grip: that\u2019s a skid or a drift.', size=11, fill='mute', mono=False)
f.text(gx+10, gy+58, 'Stiffness scales the whole curve (lower it for ice or to drift).', size=11, fill='mute', mono=False)
f.save('w6-car')
