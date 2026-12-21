from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Every frame has a budget: 16.7 ms for 60 fps, 33.3 ms for 30', size=15, weight=700, mono=False)
x0, scale = 140, 24   # px per ms
def bar(y, label, parts, note):
    f.text(20, y+20, label, size=12, weight=700, mono=False)
    x = x0
    for ms, name, col in parts:
        w = ms*scale
        f.rect(x, y, w, 30, fill=col, stroke=col, op=.35, r=3)
        if w > 40: f.text(x+w/2, y+20, name, size=10.5, anchor='middle', mono=False)
        x += w
    f.text(x+8, y+20, note, size=11, fill='mute', mono=False)
# budget line
f.line(x0+16.7*scale, 50, x0+16.7*scale, 275, stroke='bad', sw=2, dash='6 4')
f.text(x0+16.7*scale+5, 62, '16.7 ms', size=11, fill='bad')
f.text(x0, 62, '0', size=11, fill='mute')
bar(80, 'CPU, before', [(9,'scripts','c'),(3,'physics','p'),(2.5,'animation','w'),(7,'render prep','a')], '21.5 ms: CPU bound')
bar(125, 'GPU, before', [(11,'drawing','s')], '11 ms: waiting')
bar(190, 'CPU, after', [(3,'scripts','c'),(2.5,'physics','p'),(1.5,'anim','w'),(3.5,'render prep','a')], '10.5 ms')
bar(235, 'GPU, after', [(11,'drawing','s')], '11 ms: now the limit')
f.text(20, 300, 'Fix whichever side is over budget; speeding up the other side changes nothing.', size=12, mono=False)
f.text(20, 330, 'The Profiler shows the CPU side per system; the Frame Debugger shows every draw the GPU makes.', size=12, fill='mute', mono=False)
f.text(20, 355, 'Always measure in a build on the target device: the editor adds its own work to every frame.', size=12, fill='mute', mono=False)
f.save('s1-budget')
