from svg import Fig
f = Fig(900, 365)
f.text(20, 28, 'Health owns one number and announces changes; everything else listens', size=15, weight=700, mono=False)
srcs = [('Lava', 'HazardZone'), ('Bullet', 'Gun (lesson 3-2)'), ('Fall', 'fall damage'), ('Enemy', 'EnemyGun')]
for i, (a, b) in enumerate(srcs):
    y = 54 + i * 58
    f.rect(20, y, 150, 46, fill='c', stroke='c', op=.12, r=8)
    f.text(32, y + 20, a, size=12.5, weight=700); f.text(32, y + 36, b, size=10.5, fill='mute', mono=False)
    f.arrow(170, y + 23, 238, 160, stroke='c')
f.rect(242, 100, 250, 130, fill='w', stroke='w', op=.1, r=10)
f.text(256, 122, 'Health : IDamageable', size=12.5, weight=700)
f.lines(256, 144, ['TakeDamage(DamageInfo)', '  invulnerable? ignore', '  Current -= amount', '  Damaged, Changed events', '  0? → Died event'], size=11.5, gap=17)
f.text(242, 252, 'DamageInfo: amount, point,', size=11, fill='mute', mono=False)
f.text(242, 268, 'direction, source', size=11, fill='mute', mono=False)
lis = [('Health bar', 'Changed', 'g'), ('Hurt flash, sound', 'Damaged', 'a'), ('Respawn at checkpoint', 'Died', 'p'), ('Crate breaks apart', 'Died', 'p')]
for i, (a, b, col) in enumerate(lis):
    y = 54 + i * 58
    f.rect(600, y, 280, 46, fill=col, stroke=col, op=.12, r=8)
    f.text(612, y + 20, a, size=12.5, weight=700); f.text(612, y + 36, 'listens to ' + b, size=10.5, fill='mute', mono=False)
    f.arrow(492, 165, 596, y + 23, stroke=col)
f.line(20, 300, 880, 300)
f.text(20, 326, 'Health never plays sounds, moves the player or updates the UI itself. That keeps it reusable: the same component', size=12, fill='mute', mono=False)
f.text(20, 344, 'works on the player, enemies, crates and glass, and each reacts to losing health in its own way.', size=12, fill='mute', mono=False)
f.save('p7-health')
