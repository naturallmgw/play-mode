from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Numbers live in data assets; ammo lives on the player', size=15, weight=700, mono=False)
# data assets column
f.text(20, 62, 'WeaponData assets (Project window)', size=12, weight=700, mono=False)
for i, (n, sub) in enumerate([('Rifle', 'auto · 30 rounds · 600/min'), ('Pistol', 'semi · 12 rounds'), ('Shotgun', 'semi · 8 pellets · 6 shells')]):
    f.box(20, 76 + i * 62, 250, 50, n, col='p', sub=sub, size=13)
f.text(20, 280, 'AmmoType assets', size=12, weight=700, mono=False)
for i, n in enumerate(['Rifle rounds', 'Pistol rounds', 'Shells']):
    f.box(20 + i * 86, 292, 80, 40, n, col='w', size=10.5)
# gun in the middle
f.rect(350, 110, 200, 120, fill='c', stroke='c', op=.12)
f.rect(350, 110, 200, 120, stroke='c')
f.text(450, 142, 'Gun', size=15, anchor='middle', weight=700, mono=False)
f.text(450, 168, 'reads its WeaponData', size=11, anchor='middle', fill='mute', mono=False)
f.text(450, 188, 'keeps its own magazine', size=11, anchor='middle', fill='mute', mono=False)
f.text(450, 208, 'fires semi, burst or auto', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(272, 150, 348, 160)
f.text(285, 140, 'data', size=11, fill='mute')
# inventory on right
f.rect(630, 110, 250, 120, fill='w', stroke='w', op=.12)
f.rect(630, 110, 250, 120, stroke='w')
f.text(755, 142, 'AmmoInventory', size=14, anchor='middle', weight=700, mono=False)
f.text(755, 168, 'on the player', size=11, anchor='middle', fill='mute', mono=False)
f.text(755, 188, 'Rifle rounds 90 · Shells 16', size=11, anchor='middle', fill='mute', mono=False)
f.text(755, 208, 'capped by each type\u2019s maximum', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(628, 150, 552, 150)
f.text(560, 140, 'reload takes', size=11, fill='mute', mono=False)
f.arrow(755, 262, 755, 232)
f.text(690, 280, 'AmmoPickup adds', size=11, fill='mute', mono=False)
# slots
f.text(350, 278, 'WeaponSlots: keys 1, 2, 3, scroll, Q for last', size=12, weight=700, mono=False)
for i, n in enumerate(['1 Rifle', '2 Pistol', '3 Shotgun']):
    f.rect(350 + i * 90, 292, 82, 40, fill='c' if i == 0 else 'none', stroke='c', op=.15 if i == 0 else 1)
    f.text(391 + i * 90, 317, n, size=11.5, anchor='middle', mono=False)
f.line(20, 354, 880, 354)
f.text(20, 380, 'Changing a weapon\u2019s feel means editing an asset, not code. Two guns can share one ammo type.', size=12, fill='mute', mono=False)
f.save('c5-ammo')
