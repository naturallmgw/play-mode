from svg import Fig
import math
f = Fig(900, 430)
f.text(20, 28, 'Good movement forgives the player a little, and the world a lot', size=15, weight=700, mono=False)
# panel 1: timeline coyote + buffer
f.text(20, 58, 'Coyote time and jump buffering', size=12.5, weight=700, mono=False)
x0, y0, w = 30, 110, 380
f.line(x0, y0, x0 + w, y0, stroke='mute')
f.text(x0 + w, y0 + 18, 'time →', size=10.5, anchor='end', fill='mute')
f.rect(x0, y0 - 30, 150, 26, fill='w', stroke='w', op=.15, r=4); f.text(x0 + 8, y0 - 12, 'on the ledge', size=11, mono=False)
f.rect(x0 + 150, y0 - 30, 70, 26, fill='a', stroke='a', op=.2, r=4); f.text(x0 + 156, y0 - 12, 'coyote', size=11, fill='a', weight=700)
f.text(x0 + 150, y0 + 34, '↑ walked off', size=10.5, fill='mute', mono=False)
f.text(x0 + 150, y0 + 50, 'jump still works for 0.15 s', size=10.5, fill='a', mono=False)
y1 = y0 + 90
f.line(x0, y1, x0 + w, y1, stroke='mute')
f.rect(x0 + 200, y1 - 30, 60, 26, fill='p', stroke='p', op=.2, r=4); f.text(x0 + 206, y1 - 12, 'buffer', size=11, fill='p', weight=700)
f.rect(x0 + 260, y1 - 30, 120, 26, fill='w', stroke='w', op=.15, r=4); f.text(x0 + 268, y1 - 12, 'landed', size=11, mono=False)
f.text(x0 + 200, y1 + 18, '↑ pressed jump in the air,', size=10.5, fill='mute', mono=False)
f.text(x0 + 200, y1 + 34, 'remembered until landing', size=10.5, fill='p', mono=False)
# panel 2: slope
px = 460
f.line(px - 10, 46, px - 10, 300, stroke='line')
f.text(px + 10, 58, 'Slopes', size=12.5, weight=700, mono=False)
f.path(f'M {px+10} 250 L {px+70} 250 L {px+150} 194 L {px+190} 125', stroke='ink', sw=2)
f.text(px + 112, 246, '35°: walk up', size=11, fill='w', weight=700)
f.text(px + 60, 150, '60°: slide down', size=11, fill='c', weight=700)
f.arrow(px + 182, 140, px + 164, 172, stroke='c', sw=2)
f.text(px + 10, 290, 'Slope Limit (45°) decides which', size=11, fill='mute', mono=False)
f.text(px + 10, 306, 'surfaces count as floor.', size=11, fill='mute', mono=False)
# panel 3: crouch & platform
qx = 700
f.line(qx - 10, 46, qx - 10, 300, stroke='line')
f.text(qx + 4, 58, 'Crouch, then stand?', size=12.5, weight=700, mono=False)
f.rect(qx + 30, 110, 60, 14, fill='line', stroke='line', op=1, r=2); f.text(qx + 96, 121, 'beam', size=11, fill='mute')
f.rect(qx + 42, 140, 36, 70, fill='p', stroke='p', op=.15, r=18)
f.rect(qx + 42, 80, 36, 130, fill='none', stroke='c', r=18, dash='4 3')
f.text(qx + 4, 232, 'Stand only if the full-height', size=11, fill='mute', mono=False)
f.text(qx + 4, 248, 'capsule (dashed) fits.', size=11, fill='mute', mono=False)
f.text(qx + 4, 268, 'CheckCapsule says no here.', size=11, fill='c', mono=False)
# bottom platform
f.line(20, 322, 880, 322)
f.text(20, 348, 'Moving platforms', size=12.5, weight=700, mono=False)
f.rect(220, 360, 160, 16, fill='w', stroke='w', op=.3, r=3)
f.rect(282, 318 + 18, 30, 24, fill='p', stroke='p', op=.2, r=10)
f.arrow(390, 368, 450, 368, stroke='w', sw=2); f.text(458, 372, 'platform moved Δ this frame', size=11, fill='w')
f.text(20, 400, 'Remember where you stand in the platform\'s own space; each frame, move by however far that point has moved.', size=11.5, fill='mute', mono=False)
f.text(20, 416, 'Works for sliding, lifting and turning platforms alike.', size=11.5, fill='mute', mono=False)
f.save('p4-movement')
