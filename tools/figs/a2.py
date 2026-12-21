from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'The agent plans the cheapest path, not the shortest', size=15, weight=700, mono=False)
# walkable area left platform
f.rect(30, 60, 470, 260, fill='w', stroke='w', op=.08, r=6)
# mud area
f.rect(170, 120, 150, 140, fill='a', stroke='a', op=.25, r=4)
f.text(245, 150, 'Mud', size=13, anchor='middle', weight=700, mono=False)
f.text(245, 168, 'cost 5', size=11, anchor='middle', fill='mute')
# start
f.circle(70, 190, 12, fill='p', stroke='p'); f.text(70, 220, 'agent', size=11, anchor='middle', fill='mute', mono=False)
# straight path dashed through mud
f.line(84, 190, 440, 190, stroke='bad', dash='4 4')
f.text(245, 280, 'dashed: shortest, through the mud', size=10.5, anchor='middle', fill='bad', mono=False)
# chosen path around
f.path('M 84 186 L 160 100 L 340 100 L 440 186', stroke='p', sw=2.5, arrow=True)
f.text(250, 90, 'cheapest: around it', size=11, anchor='middle', fill='p', mono=False)
# crate carving hole
f.rect(380, 250, 50, 40, fill='c', stroke='c', op=.3, r=3)
f.rect(370, 240, 70, 60, stroke='c', dash='3 3', r=4)
f.text(405, 316, 'crate carves a hole', size=10.5, anchor='middle', fill='c', mono=False)
# gap
f.text(530, 300, 'gap', size=11, anchor='middle', fill='mute', mono=False)
# right platform
f.rect(560, 60, 320, 260, fill='w', stroke='w', op=.08, r=6)
f.circle(820, 190, 10, fill='none', stroke='p', sw=2); f.text(820, 220, 'goal', size=11, anchor='middle', fill='mute', mono=False)
# link arc
f.path('M 452 190 Q 530 120 600 190', stroke='g', sw=2.5, arrow=True)
f.text(527, 104, 'NavMeshLink', size=11, anchor='middle', fill='g')
f.text(527, 120, 'jump', size=11, anchor='middle', fill='g', mono=False)
f.line(605, 190, 806, 190, stroke='p', sw=2.5, arrow=True)
f.line(20, 340, 880, 340)
f.text(20, 366, 'Areas give parts of the NavMesh a cost; links join pieces the mesh can\u2019t; obstacles cut holes that move.', size=12, fill='mute', mono=False)
f.text(20, 386, 'The NavMeshAgent follows the path and steers around other agents on its own.', size=12, fill='mute', mono=False)
f.save('a2-navmesh')
