from svg import Fig
f = Fig(900, 450)
f.text(20, 28, 'Code sets a few parameters; the Animator picks and blends the clips', size=15, weight=700, mono=False)
# top: blend tree on Speed
f.text(20, 60, '1D blend tree on Speed (metres per second)', size=13, weight=700, mono=False)
x0, x1, y = 60, 600, 140
f.line(x0, y, x1, y, stroke='mute', sw=2)
pts = [(0, 'Idle', 'b'), (4, 'Walk', 'p'), (7, 'Run', 'c')]
sx = lambda v: x0 + (x1 - x0) * v / 7.5
for v, n, col in pts:
    f.line(sx(v), y - 8, sx(v), y + 8, stroke='ink', sw=2)
    f.text(sx(v), y + 26, str(v), size=12, anchor='middle', fill='mute')
    f.box(sx(v) - 38, 76, 76, 30, n, col, size=12.5)
# weights for speed 5.5
s = 5.5
f.path(f'M {sx(s)} {y - 22} L {sx(s)} {y + 4}', stroke='a', sw=2.5, arrow=True)
f.text(sx(s), y - 28, 'Speed = 5.5', size=12, anchor='middle', fill='a', weight=700)
f.text(620, 96, 'At 5.5 it plays', size=12.5, fill='mute', mono=False)
f.text(620, 116, 'Walk at 50% and Run at 50%,', size=12.5, fill='mute', mono=False)
f.text(620, 136, 'in step with each other.', size=12.5, fill='mute', mono=False)
f.line(20, 178, 880, 178)
# bottom: state machine
f.text(20, 206, 'The state machine around it', size=13, weight=700, mono=False)
st = {'Loco': (60, 240, 'Locomotion', 'blend tree', 'p'), 'Jump': (330, 230, 'Jump', 'take-off clip', 'a'), 'Air': (600, 300, 'InAir', 'falling loop', 'g'), 'Land': (330, 360, 'Land', 'short landing', 'b')}
for k, (x, yy, n, sub, col) in st.items():
    f.box(x, yy, 190, 50, n, col, size=13.5, sub=sub)
def tr(x1_, y1_, x2_, y2_, label, lx, ly):
    f.arrow(x1_, y1_, x2_, y2_, stroke='mute', sw=1.6)
    f.text(lx, ly, label, size=11.5, fill='ink', mono=True)
tr(250, 258, 328, 252, 'Jump (trigger)', 248, 236)
tr(520, 262, 600, 310, 'after the clip', 540, 268)
tr(250, 275, 600, 318, '', 0, 0)
f.text(330, 300, 'Grounded = false', size=11.5)
tr(640, 352, 522, 380, 'Grounded = true', 580, 400)
tr(330, 385, 252, 290, 'after the clip', 160, 350)
f.text(20, 436, 'The script never says "play the run animation". It reports facts (speed, grounded, jumped) and the Animator decides.', size=12.5, fill='mute', mono=False)
f.save('p3-animator')
