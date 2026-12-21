from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'Dialogue is a graph of lines; quests are counters with a reward', size=15, weight=700, mono=False)
nodes = {'greet': (20, 70, '"Wolves took my sheep."'), 'ask': (300, 40, '"Can you deal with them?"'), 'rude': (300, 130, '"Then leave me be."'),
         'accept': (580, 40, 'starts quest: 5 wolves'), 'remind': (20, 190, '"Still wolves out there."'), 'thanks': (20, 260, '"Thank you! Take this."')}
for k, (x, y, t) in nodes.items():
    col = 'p' if k in ('greet', 'remind', 'thanks') else ('g' if k == 'accept' else 'a')
    f.rect(x, y, 230, 52, fill=col, stroke=col, op=.12, r=8)
    f.text(x + 10, y + 20, k, size=11, weight=700)
    f.text(x + 10, y + 40, t, size=11, mono=False)
f.arrow(250, 90, 298, 70); f.text(254, 70, 'I\u2019ll help', size=10, fill='mute', mono=False)
f.arrow(250, 104, 298, 150); f.text(150, 140, 'Not my problem', size=10, fill='mute', mono=False)
f.arrow(530, 66, 578, 66)
f.text(20, 345, 'The NPC picks its first line from flags: quest done \u2192 thanks, quest active \u2192 remind, otherwise greet.', size=11.5, fill='mute', mono=False)
# quest log
qx = 300
f.rect(qx, 210, 560, 110, fill='panel', stroke='line', op=1, r=8)
f.text(qx + 16, 236, 'Quest log', size=12.5, weight=700, mono=False)
f.text(qx + 16, 262, 'Wolf trouble', size=12, weight=700, mono=False)
f.text(qx + 16, 284, 'Kill wolves', size=11.5, mono=False)
f.rect(qx + 140, 274, 220, 12, stroke='line', r=3); f.rect(qx + 140, 274, 132, 12, fill='g', stroke='none', op=.6, r=3)
f.text(qx + 370, 284, '3 / 5', size=11.5)
f.text(qx + 16, 306, 'Each wolf\u2019s death reports "Kill, wolf"; the log counts it for every active quest that wants it.', size=10.5, fill='mute', mono=False)
f.text(20, 372, 'Lines, choices and quests are assets: writers can edit them without touching code.', size=11.5, fill='mute', mono=False)
f.save('g10-dialogue')
