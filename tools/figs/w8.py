from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'The same player, played with thumbs', size=15, weight=700, mono=False)
# phone
x, y, w, h = 20, 50, 560, 280
f.rect(x, y, w, h, fill='panel', stroke='ink', op=1, r=30)
f.rect(x+12, y+110, 14, 60, fill='ink', stroke='ink', op=.8, r=7)   # notch on the left side
sa = (x+48, y+18, w-66, h-36)
f.add(f'<rect x="{sa[0]}" y="{sa[1]}" width="{sa[2]}" height="{sa[3]}" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.5" stroke-dasharray="6 4"/>')
f.text(sa[0]+8, sa[1]+16, 'safe area: UI stays inside', size=10.5, fill='ok', mono=False)
# left zone
f.add(f'<rect x="{sa[0]+6}" y="{sa[1]+30}" width="{sa[2]/2-12}" height="{sa[3]-40}" rx="8" fill="var(--p)" fill-opacity=".08" stroke="none"/>')
f.circle(x+150, y+160, 42, fill='none', stroke='p', sw=2)
f.circle(x+170, y+148, 18, fill='p', stroke='p')
f.text(x+150, y+222, 'floating stick: appears', size=10.5, anchor='middle', fill='p', mono=False)
f.text(x+150, y+236, 'where the thumb lands', size=10.5, anchor='middle', fill='p', mono=False)
# right zone
f.add(f'<rect x="{sa[0]+sa[2]/2+6}" y="{sa[1]+30}" width="{sa[2]/2-12}" height="{sa[3]-40}" rx="8" fill="var(--a)" fill-opacity=".08" stroke="none"/>')
f.text(x+390, y+110, 'drag here to look', size=11, anchor='middle', fill='a', mono=False)
f.arrow(x+350, y+130, x+430, y+130, stroke='a')
for bx, by, lab, col in ((x+480, y+185, 'Fire', 'c'), (x+415, y+215, 'Jump', 'w')):
    f.circle(bx, by, 24, fill=col, stroke=col)
    f.text(bx, by+4, lab, size=10.5, anchor='middle', fill='bg', weight=700, mono=False)
# pipeline
px = 620
f.text(px, 70, 'No new player code', size=13, weight=700, mono=False)
steps = [('On-screen controls', 'pretend to be a gamepad', 'p'), ('Input Actions', 'Move, Look, Jump, Fire', 'a'), ('Your player scripts', 'unchanged from World 2', 'w')]
for i,(t,d,c) in enumerate(steps):
    yy = 90 + i*85
    f.rect(px, yy, 260, 58, fill=c, stroke=c, op=.14, r=10)
    f.text(px+130, yy+25, t, size=12.5, weight=700, anchor='middle', fill=c, mono=False)
    f.text(px+130, yy+44, d, size=11, anchor='middle', fill='mute', mono=False)
    if i < 2: f.arrow(px+130, yy+60, px+130, yy+83)
f.text(20, 370, 'Phones also need a steady 30 or 60 frames per second, less heat, and UI that fits every screen shape.', size=12, fill='mute', mono=False)
f.save('w8-mobile')
