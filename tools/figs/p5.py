from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Steer the velocity toward what the player wants, with a limited push', size=15, weight=700, mono=False)
# vector diagram
ox, oy = 110, 230
f.circle(ox, oy, 6, fill='ink', stroke='ink')
f.arrow(ox, oy, ox + 170, oy - 30, stroke='mute', sw=2.5); f.text(ox + 176, oy - 30, 'current velocity', size=11.5, fill='mute')
f.arrow(ox, oy, ox + 60, oy - 160, stroke='p', sw=2.5); f.text(ox + 66, oy - 166, 'wanted velocity', size=11.5, fill='p', weight=700)
f.arrow(ox + 170, oy - 30, ox + 60, oy - 160, stroke='a', sw=2, dash='5 4'); f.text(ox + 124, oy - 104, 'difference', size=11, fill='a')
f.arrow(ox + 170, oy - 30, ox + 132, oy - 75, stroke='a', sw=3); f.text(ox + 176, oy - 66, 'this step: at most', size=11, fill='a', weight=700)
f.text(ox + 176, oy - 52, 'maxAccel × Δt', size=11, fill='a', weight=700)
f.lines(20, 290, ['Each FixedUpdate: work out the velocity the input asks for,', 'then add a push toward it, no bigger than the', 'acceleration allows. Explosions, slopes and', 'collisions still change the velocity in between.'], size=11.5, fill='mute', mono=False)
# comparison table
x0 = 440
f.line(x0 - 20, 50, x0 - 20, 400, stroke='line')
f.text(x0, 58, 'CharacterController or Rigidbody?', size=12.5, weight=700, mono=False)
rows = [('', 'CharacterController', 'Rigidbody'), ('Moved by', 'your Move() calls', 'forces and velocity'),
        ('Pushed by explosions', 'only if you code it', 'yes, for free'), ('Pushes crates', 'only if you code it', 'yes, by mass'),
        ('Slopes and steps', 'built in', 'you handle them'), ('Precise, snappy', 'easy', 'needs tuning'), ('Good for', 'most action games', 'balls, vehicles, toys')]
for i, (a, b, c) in enumerate(rows):
    y = 86 + i * 40
    if i: f.line(x0, y - 22, 880, y - 22, stroke='line', sw=1)
    f.text(x0, y, a, size=11.5, weight=700 if i else 400, mono=False)
    f.text(x0 + 140, y, b, size=11.5, fill='p' if i == 0 else 'ink', weight=700 if i == 0 else 400, mono=False)
    f.text(x0 + 290, y, c, size=11.5, fill='w' if i == 0 else 'ink', weight=700 if i == 0 else 400, mono=False)
f.save('p5-rigidbody')
