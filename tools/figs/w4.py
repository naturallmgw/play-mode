from svg import Fig
f = Fig(900, 395)
f.text(20, 28, 'A shader runs twice: once per vertex, once per pixel', size=15, weight=700, mono=False)
f.box(20, 50, 190, 70, 'Mesh', col='mute', sub='vertices, normals, UVs')
f.box(250, 50, 190, 70, 'Vertex stage', col='p', sub='move vertices (waves, wind)')
f.box(480, 50, 190, 70, 'Fragment stage', col='a', sub='colour of each pixel')
f.box(710, 50, 170, 70, 'Screen', col='mute', sub='blended into the frame')
for x in (210, 440, 670):
    f.arrow(x+2, 85, x+38, 85)
f.text(20, 160, 'The dissolve graph in this lesson', size=13, weight=700, mono=False)
nodes = [(20,'Noise','Simple Noise on UVs','c'),(200,'Compare','noise \u2212 Dissolve','w'),(380,'Alpha Clip','below 0 is cut away','bad'),(560,'Edge glow','thin band near 0\n\u00d7 bright colour','a'),(740,'Emission','added on top','y')]
for x,t,s,c in nodes:
    f.rect(x, 175, 150, 80, fill=c, stroke=c, op=.15, r=10)
    f.text(x+75, 200, t, size=13, weight=700, anchor='middle', fill=c, mono=False)
    for i,l in enumerate(s.split('\n')):
        f.text(x+75, 222+i*16, l, size=11, anchor='middle', fill='mute', mono=False)
for x in (170, 350, 530, 710):
    f.arrow(x+2, 215, x+28, 215)
# dissolve progress swatches
for i,v in enumerate([0, .3, .6, .9]):
    x = 120 + i*190
    import random
    rnd = random.Random(3)
    for gy in range(5):
        for gx in range(12):
            n = rnd.random()
            if n < v: continue
            col = 'a' if n < v + 0.08 and v > 0 else 'p'
            f.rect(x + gx*10, 285 + gy*10, 10, 10, fill=col, stroke='none', op=.9 if col=='a' else .45, r=0)
    f.text(x+60, 352, f'Dissolve = {v}', size=11, anchor='middle', fill='mute')
f.text(20, 385, 'Scripts only set numbers (Dissolve, FlashAmount); the graph turns them into pixels.', size=12, fill='mute', mono=False)
f.save('w4-shaders')
