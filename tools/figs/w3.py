from svg import Fig
f = Fig(900, 370)
f.text(20, 28, 'A particle\u2019s life, and the modules that shape it', size=15, weight=700, mono=False)
mods = [(20,'Emission','how many, how often\n(rate or bursts)','p'),
        (195,'Shape','where they start\n(cone, sphere, mesh)','c'),
        (370,'Over lifetime','size, colour, speed\nchange as it ages','w'),
        (545,'Collision','bounce, die, send\nevents to scripts','a'),
        (720,'Renderer','billboards, trails,\nmaterial and sorting','s')]
for x,t,s,c in mods:
    f.rect(x, 55, 160, 95, fill=c, stroke=c, op=.15, r=10)
    f.text(x+80, 80, t, size=13, weight=700, anchor='middle', fill=c, mono=False)
    for i,l in enumerate(s.split('\n')):
        f.text(x+80, 104+i*17, l, size=11, anchor='middle', fill='mute', mono=False)
for x in (180,355,530,705):
    f.arrow(x, 102, x+15, 102)
# lifetime strip
f.text(20, 185, 'One particle from birth to death', size=13, weight=700, mono=False)
for i,(r,op) in enumerate([(5,.9),(8,.8),(12,.6),(16,.4),(20,.25),(24,.1)]):
    col='a' if i<2 else 'mute'
    f.add(f'<circle cx="{70+i*80}" cy="225" r="{r}" fill="var(--{col})" fill-opacity="{op}" stroke="none"/>')
f.text(70, 268, 'born: small, bright', size=10.5, anchor='middle', fill='mute', mono=False)
f.text(470, 268, 'dies: large, faded', size=10.5, anchor='middle', fill='mute', mono=False)
# car stages
f.text(560, 185, 'Burning car, driven by its Health', size=13, weight=700, mono=False)
stages=[('100\u201350%','nothing','ok'),('50%','smoke','mute'),('25%','fire + sparks','a'),('0','explosion','bad')]
for i,(h,e,c) in enumerate(stages):
    y=205+i*28
    f.rect(560, y, 320, 22, fill=c, stroke=c, op=.18, r=6)
    f.text(575, y+15, h, size=11, weight=700, fill=c, mono=False)
    f.text(680, y+15, e, size=11, mono=False)
f.text(20, 350, 'The Particle System runs on the CPU and suits most effects; VFX Graph runs on the GPU for millions of particles.', size=12, fill='mute', mono=False)
f.save('w3-particles')
