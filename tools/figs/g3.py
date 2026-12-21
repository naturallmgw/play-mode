from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'A shooter HUD: every piece listens for events and draws itself', size=15, weight=700, mono=False)
X, Y, W, H = 40, 50, 620, 340
f.rect(X, Y, W, H, fill='panel', stroke='line', op=1, r=8)
# health bottom-left
f.rect(X + 20, Y + H - 44, 200, 18, stroke='line', r=4)
f.rect(X + 20, Y + H - 44, 120, 18, fill='w', stroke='none', op=.6, r=4)
f.rect(X + 140, Y + H - 44, 30, 18, fill='ink', stroke='none', op=.15, r=0)
f.text(X + 20, Y + H - 54, 'health 60 / 100', size=10.5, fill='mute')
# ammo bottom-right
f.text(X + W - 20, Y + H - 30, '24 / 90', size=20, anchor='end', weight=700)
f.text(X + W - 20, Y + H - 56, 'Rifle  Auto', size=11, anchor='end', fill='mute', mono=False)
# crosshair
cx, cy = X + W / 2, Y + H / 2
for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
    f.line(cx + dx * 14, cy + dy * 14, cx + dx * 24, cy + dy * 24, stroke='ink', sw=2)
f.text(cx + 30, cy - 18, 'gap = spread', size=10.5, fill='mute', mono=False)
# damage indicator
f.path(f'M {cx-70} {cy-40} A 80 80 0 0 1 {cx-40} {cy-70}', stroke='bad', sw=5)
f.text(cx - 30, cy - 80, 'damage from this side', size=10.5, fill='bad', mono=False)
# minimap
f.circle(X + W - 70, Y + 70, 50, fill='bg', stroke='line', sw=2)
f.add(f'<polygon points="{X+W-70},{Y+60} {X+W-76},{Y+78} {X+W-64},{Y+78}" fill="var(--p)"/>')
for ex, ey in [(-25, -20), (20, 15), (10, -30)]: f.circle(X + W - 70 + ex, Y + 70 + ey, 4, fill='c', stroke='c')
f.text(X + W - 70, Y + 136, 'minimap camera', size=10.5, anchor='middle', fill='mute', mono=False)
# enemy world bar
f.rect(X + 120, Y + 120, 50, 6, fill='c', stroke='c', op=.7, r=2)
f.circle(X + 145, Y + 150, 16, fill='c', stroke='c')
f.text(X + 100, Y + 112, 'bar over enemy (world space)', size=10.5, fill='mute', mono=False)
# legend right
lx = 690
items = [('Health bar', 'Health.Damaged'), ('Ammo', 'Gun.AmmoChanged'), ('Crosshair', 'Gun.CurrentSpread'), ('Damage arrow', 'player Damaged + source'), ('Minimap', 'top-down camera \u2192 texture'), ('Enemy bars', 'world-space canvas')]
f.text(lx, 70, 'Driven by', size=12.5, weight=700, mono=False)
for i, (a, b) in enumerate(items):
    f.text(lx, 100 + i * 44, a, size=12, weight=700, mono=False)
    f.text(lx, 118 + i * 44, b, size=10.5, fill='mute')
f.save('g3-hud')
