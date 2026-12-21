from svg import Fig
f = Fig(900, 345)
f.text(20, 28, 'Load what you need, when you need it; show text in the player\u2019s language', size=15, weight=700, mono=False)
# left: memory over time
f.text(20, 62, 'Memory while playing', size=13, weight=700, mono=False)
gx, gy, w, h = 40, 230, 380, 140
f.line(gx, gy, gx+w, gy, stroke='ink'); f.line(gx, gy, gx, gy-h, stroke='ink')
f.text(gx+w, gy+16, 'time', size=10.5, anchor='end', fill='mute', mono=False)
f.add(f'<path d="M{gx} {gy-115} L{gx+w} {gy-115}" stroke="var(--bad)" stroke-width="2.5" fill="none"/>')
f.text(gx+8, gy-122, 'everything referenced in the scene, loaded at start', size=10.5, fill='bad', mono=False)
pts = f'M{gx} {gy-30} L{gx+80} {gy-30} L{gx+90} {gy-75} L{gx+170} {gy-75} L{gx+180} {gy-35} L{gx+240} {gy-35} L{gx+250} {gy-90} L{gx+330} {gy-90} L{gx+340} {gy-40} L{gx+w} {gy-40}'
f.add(f'<path d="{pts}" stroke="var(--ok)" stroke-width="2.5" fill="none"/>')
f.text(gx+95, gy-82, 'area A loaded', size=10, fill='ok', mono=False)
f.text(gx+255, gy-97, 'boss loaded', size=10, fill='ok', mono=False)
f.text(gx, gy+40, 'Addressables: load by address, release when done', size=11.5, fill='ok', mono=False)
f.text(gx, gy+58, 'Load and Release always come in pairs', size=11, fill='mute', mono=False)
# right: localization tables
x = 480
f.text(x, 62, 'A string table', size=13, weight=700, mono=False)
rows = [('Key','English','Spanish'),('menu.play','Play','Jugar'),('menu.quit','Quit','Salir'),('hud.ammo','Ammo {0}/{1}','Munici\u00f3n {0}/{1}')]
cw = [120, 130, 130]
for r,row in enumerate(rows):
    y = 78 + r*34
    cx = x
    for c,cell in enumerate(row):
        f.rect(cx, y, cw[c], 30, fill='panel' if r else 'p', stroke='line', op=1 if r else .2, r=0)
        f.text(cx+8, y+20, cell, size=11, weight=700 if r==0 else 400, mono=(c==0 and r>0))
        cx += cw[c]
f.text(x, 240, 'UI asks for a key, never for English text.', size=11.5, mono=False)
f.text(x, 258, 'Changing the locale updates every label at once.', size=11, fill='mute', mono=False)
f.text(x, 276, '{0} and {1} are filled in by code (smart strings).', size=11, fill='mute', mono=False)
f.text(20, 330, 'Both packages come from the Package Manager: Addressables and Localization.', size=12, fill='mute', mono=False)
f.save('g11-addressables')
