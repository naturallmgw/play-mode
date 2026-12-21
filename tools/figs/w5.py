from svg import Fig
f = Fig(900, 345)
f.text(20, 28, 'A Timeline: tracks of clips over time, played by a Playable Director', size=15, weight=700, mono=False)
x0, x1 = 170, 860
def tx(s): return x0 + (x1 - x0) * s / 12
# ruler
f.line(x0, 55, x1, 55, stroke='mute')
for s in range(0, 13, 2):
    f.line(tx(s), 50, tx(s), 60, stroke='mute')
    f.text(tx(s), 46, f'{s}s', size=10, anchor='middle', fill='mute')
tracks = [('Cinemachine', 'p', [(0,4,'Wide shot'),(3.3,8,'Close-up'),(7.3,12,'Over shoulder')]),
          ('Animation', 'w', [(0.5,7,'Guard walks to gate'),(7,11,'Guard turns, waves')]),
          ('Activation', 'c', [(5,12,'Gate open')]),
          ('Audio', 'a', [(0,12,'Music and wind')]),
          ('Subtitles', 's', [])]
for i,(name,col,clips) in enumerate(tracks):
    y = 75 + i*42
    f.text(20, y+20, name, size=12, weight=700, fill=col, mono=False)
    f.rect(x0, y, x1-x0, 30, fill='panel', stroke='line', op=1, r=4)
    for a,b,lab in clips:
        f.rect(tx(a), y+3, tx(b)-tx(a), 24, fill=col, stroke=col, op=.3, r=4)
        lx = tx(a)+8 if a in (0,0.5,5,7) else tx(a+0.7)+8
        f.text(lx, y+19, lab, size=10.5, mono=False)
# blend marks
for s in (3.3, 7.3):
    f.add(f'<path d="M{tx(s)} {102} L{tx(s+0.7)} {78}" stroke="var(--p)" stroke-width="1.5" fill="none"/>')
# subtitle markers
ys = 75 + 4*42
for s, lab in ((1,'"Halt!"'),(5,'"Open the gate."'),(9,'"Go on, then."')):
    f.add(f'<path d="M{tx(s)-6} {ys+4} L{tx(s)+6} {ys+4} L{tx(s)} {ys+16} Z" fill="var(--s)"/>')
    f.text(tx(s)+10, ys+22, lab, size=10.5, mono=False)
# playhead
f.line(tx(6), 50, tx(6), ys+34, stroke='bad', sw=2)
f.text(tx(6)+5, ys+48, 'playhead', size=10.5, fill='bad', mono=False)
f.text(20, 335, 'At the end the Director stops, the player\u2019s camera and controls come back, and the game carries on.', size=12, fill='mute', mono=False)
f.save('w5-timeline')
