from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'A prefab is a saved GameObject; every copy in a scene follows it', size=15, weight=700, mono=False)
# asset
f.rect(20, 56, 200, 150, fill='p', stroke='p', op=.1, r=10)
f.text(36, 80, 'Coin.prefab', size=13, weight=700)
f.text(36, 96, 'in the Project window', size=11, fill='mute', mono=False)
for i, t in enumerate(['Transform', 'Mesh Renderer', 'Sphere Collider', 'Coin (script)', 'value = 1']):
    f.text(44, 122 + i * 17, t, size=11.5, fill='ink' if i < 4 else 'p')
# instances
xs = [300, 430, 560]
for i, x in enumerate(xs):
    f.rect(x, 84, 110, 64, fill='panel', stroke='p', r=8)
    f.text(x + 55, 110, f'Coin ({i})' if i else 'Coin', size=12, anchor='middle', weight=700)
    f.text(x + 55, 128, 'value = 1' if i != 2 else 'value = 5', size=11, anchor='middle', fill='p' if i != 2 else 'a', weight=400 if i != 2 else 700)
    f.arrow(x + 55, 64, x + 55, 82, stroke='p')
f.path('M 220 110 L 260 110 L 260 64 L 615 64', stroke='p')
f.text(560 + 55, 164, 'override (bold)', size=11, anchor='middle', fill='a', mono=False)
f.text(300, 186, 'Edit the prefab once → every coin changes,', size=11.5, fill='mute', mono=False)
f.text(300, 202, 'except values a copy has overridden.', size=11.5, fill='mute', mono=False)
# variant and nested
f.rect(700, 56, 180, 70, fill='a', stroke='a', op=.1, r=8)
f.text(712, 80, 'GoldCoin.prefab', size=12, weight=700); f.text(712, 97, 'variant of Coin', size=11, fill='mute', mono=False); f.text(712, 113, 'value = 10, gold material', size=11, fill='a', mono=False)
f.rect(700, 140, 180, 70, fill='b', stroke='b', op=.1, r=8)
f.text(712, 164, 'CoinStack.prefab', size=12, weight=700); f.text(712, 181, 'nested: holds 5 Coins', size=11, fill='mute', mono=False); f.text(712, 197, 'edits to Coin still flow in', size=11, fill='mute', mono=False)
# code lifecycle
f.line(20, 236, 880, 236)
f.text(20, 262, 'At run time', size=12.5, weight=700, mono=False)
boxes = [('Instantiate(coinPrefab, pos, rot)', 'makes a new copy: allocation, Awake, OnEnable', 'b'),
         ('Destroy(coin.gameObject)', 'removed at the end of the frame; garbage later', 'c'),
         ('pool.Get() / pool.Release(coin)', 'reuse switched-off copies: no new objects', 'w')]
for i, (a, b, col) in enumerate(boxes):
    x = 20 + i * 292
    f.rect(x, 276, 276, 60, fill=col, stroke=col, op=.12, r=8)
    f.text(x + 12, 300, a, size=11.5, weight=700)
    f.text(x + 12, 320, b, size=11, fill='mute', mono=False)
f.text(20, 372, 'Spawning and destroying a few objects is fine. Hundreds per second (bullets, coins, sparks) make garbage', size=12, fill='mute', mono=False)
f.text(20, 390, 'and hitches, so games keep a pool: switch objects off instead of destroying them, and switch them back on to reuse.', size=12, fill='mute', mono=False)
f.save('b5-prefabs')
