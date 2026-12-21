from svg import Fig
f = Fig(900, 355)
f.text(20, 28, 'Grey-box with your player\u2019s real measurements', size=15, weight=700, mono=False)
gy = 300; s = 50  # px per metre
f.line(20, gy, 880, gy, stroke='ink', sw=1.5)
# player
f.rect(60, gy - 1.8 * s, 0.6 * s, 1.8 * s, fill='p', stroke='p', op=.25, r=12)
f.text(75, gy + 18, 'player 1.8 m', size=10.5, anchor='middle', fill='mute', mono=False)
# step
f.rect(150, gy - 0.3 * s, 60, 0.3 * s, fill='line', stroke='line', op=1, r=0)
f.text(180, gy + 18, 'step 0.3 m', size=10.5, anchor='middle', fill='mute', mono=False)
# jumpable ledge
f.rect(240, gy - 1.0 * s, 80, 1.0 * s, fill='w', stroke='w', op=.25, r=0)
f.text(280, gy + 18, 'ledge 1.0 m: jumpable', size=10.5, anchor='middle', fill='w', mono=False)
f.rect(350, gy - 2.0 * s, 80, 2.0 * s, fill='c', stroke='c', op=.2, r=0)
f.text(390, gy + 18, 'wall 2 m: blocks', size=10.5, anchor='middle', fill='c', mono=False)
f.line(230, gy - 1.2 * s, 335, gy - 1.2 * s, stroke='w', dash='4 4')
f.text(232, gy - 1.2 * s - 8, 'max jump 1.2 m', size=10.5, fill='w', mono=False)
# door
dx = 520
f.rect(dx, gy - 3 * s, 140, 3 * s - 0.01, fill='line', stroke='line', op=.6, r=0)
f.rect(dx + 40, gy - 2.2 * s, 60, 2.2 * s, fill='bg', stroke='ink', op=1, r=0)
f.text(dx + 70, gy + 18, 'door 1.2 \u00d7 2.2 m', size=10.5, anchor='middle', fill='mute', mono=False)
# sightline
f.line(80, gy - 1.6 * s, 840, 80, stroke='a', dash='6 4')
f.circle(840, 80, 8, fill='a', stroke='a')
f.text(760, 70, 'landmark', size=10.5, fill='a', mono=False)
f.text(500, 110, 'sight line: what the player sees first', size=10.5, fill='a', mono=False)
f.text(20, 345, 'Block out the whole level in plain shapes at these sizes, play it, fix it, and only then replace boxes with art.', size=12, fill='mute', mono=False)
f.save('w1-greybox')
