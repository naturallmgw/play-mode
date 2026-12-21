from svg import Fig
f = Fig(900, 365)
f.text(20, 28, 'The capstone: one level, start to finish', size=15, weight=700, mono=False)
flow = [(20,'Main menu','p','5-1, 5-4'),(185,'Intro cutscene','s','6-5'),(350,'The level','w','objectives'),(565,'Ending screen','a','stats, credits'),(740,'Back to menu','p','5-4')]
for x,t,c,sub in flow:
    w = 195 if t=='The level' else 145
    f.box(x, 50, w, 58, t, col=c, size=12.5, sub=sub)
for a,b in ((165,185),(330,350),(545,565),(710,740)):
    f.arrow(a+1, 79, b-1, 79)
# objectives inside level
objs = ['1. Reach the gate', '2. Clear the courtyard (6 guards)', '3. Survive the waves', '4. Defeat the boss', '5. Get to the exit']
f.text(350, 140, 'Objectives, one at a time', size=12, weight=700, fill='w', mono=False)
for i,o in enumerate(objs):
    f.rect(350, 152+i*30, 260, 24, fill='w', stroke='w', op=.12, r=6)
    f.text(362, 168+i*30, o, size=11, mono=False)
# systems on the left
f.text(20, 140, 'Systems from every world', size=12, weight=700, mono=False)
sysl = ['Player and animation: World 2','Weapons and damage: World 3','Guards, waves, boss: World 4','HUD, pause, audio, saving: World 5','Lighting, effects, cutscene: World 6','Profiling and a build: World 7']
for i,s in enumerate(sysl):
    f.text(20, 165+i*25, '\u2022 ' + s, size=11, mono=False)
# right: done means
f.text(640, 140, 'Done means', size=12, weight=700, fill='a', mono=False)
done = ['plays start to end', 'can be lost and retried', 'settings and saves work', '60 fps on your PC', 'a build a friend can run']
for i,d in enumerate(done):
    f.text(640, 165+i*25, '\u2713 ' + d, size=11, mono=False)
f.text(20, 350, 'Small and finished beats big and unfinished: cut features until the whole loop works, then polish.', size=12, fill='mute', mono=False)
f.save('s5-capstone')
