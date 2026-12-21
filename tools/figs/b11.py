from svg import Fig
f = Fig(900, 385)
f.text(20, 28, 'A coroutine runs a little, pauses, and carries on in a later frame', size=15, weight=700, mono=False)
x0, fw = 150, 44
for i in range(16):
    f.rect(x0 + i*fw, 50, fw-4, 26, fill='panel', stroke='line', op=1, r=4)
    f.text(x0 + i*fw + (fw-4)/2, 68, str(i+1), size=10, anchor='middle', fill='mute')
f.text(20, 68, 'Frames', size=12, weight=700, mono=False)
rows = [
 ('Update', 'mute', [(i, '') for i in range(16)]),
 ('yield return null', 'p', [(0,'part 1'),(1,'part 2'),(2,'part 3')]),
 ('WaitForSeconds(0.2)', 'w', [(0,'start'),(12,'resume')]),
 ('WaitUntil(door open)', 'a', [(0,'start'),(7,'resume')]),
]
for r,(name,c,marks) in enumerate(rows):
    y = 100 + r*52
    f.text(20, y+18, name, size=11.5, weight=700, fill=c)
    f.line(x0, y+13, x0+16*fw-4, y+13, stroke='line', dash='3 4')
    for i, lab in marks:
        f.rect(x0+i*fw, y, fw-4, 26, fill=c, stroke=c, op=.45 if lab else .2, r=4)
        if lab: f.text(x0+i*fw+(fw-4)/2, y+41, lab, size=9.5, anchor='middle', fill=c, mono=False)
f.text(20, 325, 'Unity checks each waiting coroutine once per frame and runs it again only when its condition is met.', size=12, mono=False)
f.text(20, 347, 'async/await with Awaitable does the same job with ordinary methods that can return values.', size=12, fill='mute', mono=False)
f.text(20, 369, 'Both run on the main thread: a long loop with no yield or await still freezes the game.', size=12, fill='mute', mono=False)
f.save('b11-coroutines')
