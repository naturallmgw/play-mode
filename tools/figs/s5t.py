from svg import Fig
f = Fig(900, 300)
f.text(20, 28, 'Two kinds of tests, one Test Runner', size=15, weight=700, mono=False)
f.rect(20, 50, 420, 160, fill='p', stroke='p', op=.12, r=12)
f.text(230, 78, 'Edit Mode tests', size=14, weight=700, anchor='middle', fill='p', mono=False)
for i,l in enumerate(['plain C# classes: inventory, maths, save data','run instantly, without pressing Play','[Test] methods with Assert','most tests should be these']):
    f.text(40, 108+i*26, '\u2022 ' + l, size=11.5, mono=False)
f.rect(460, 50, 420, 160, fill='w', stroke='w', op=.12, r=12)
f.text(670, 78, 'Play Mode tests', size=14, weight=700, anchor='middle', fill='w', mono=False)
for i,l in enumerate(['real GameObjects and components','Awake, Update and physics really run','[UnityTest] with yield to wait frames','slower: test what needs the engine']):
    f.text(480, 108+i*26, '\u2022 ' + l, size=11.5, mono=False)
# arrange act assert
y = 235
for i,(t,c) in enumerate([('Arrange: set things up','mute'),('Act: do one thing','a'),('Assert: check the result','ok')]):
    x = 20 + i*295
    f.rect(x, y, 270, 40, fill=c, stroke=c, op=.18, r=8)
    f.text(x+135, y+25, t, size=12, weight=700, anchor='middle', mono=False)
    if i < 2: f.arrow(x+272, y+20, x+293, y+20)
f.save('s5-tests')
