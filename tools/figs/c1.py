from svg import Fig
f = Fig(900, 470)
f.text(20, 28, 'The gun rides on the right hand; the left hand is pulled onto the gun by IK', size=15, weight=700, mono=False)
f.text(20, 60, 'In the Hierarchy (Model is the Mixamo character)', size=13, weight=700, mono=False)
rows = [(0, 'Model', 'Animator, Rig Builder', 'p'),
        (1, 'mixamorig:Hips ... RightHand', 'bones, moved by the animation', 'dim'),
        (2, 'WeaponSocket', 'empty: corrects the hand bone\'s axes', 'a'),
        (3, 'Rifle', 'Weapon script; its pivot is the grip', 'c'),
        (4, 'LeftHandGrip', 'where the left hand belongs', 'c'),
        (4, 'Muzzle', 'where bullets start (lesson 3-2)', 'c'),
        (3, 'LeftHandTarget', 'IK target, moved to LeftHandGrip', 'g'),
        (1, 'Rig', 'Rig: weight 0 to 1 from code', 'g'),
        (2, 'LeftArmIK', 'Two Bone IK: LeftArm, ForeArm, Hand', 'g')]
for i, (d, name, sub, col) in enumerate(rows):
    y = 74 + i * 40
    x = 24 + d * 26
    f.rect(x, y, 360 - d * 26, 32, fill=col, stroke=col, op=.13, r=7)
    f.text(x + 10, y + 14, name, size=12, weight=700)
    f.text(x + 10, y + 27, sub, size=10.5, fill='mute', mono=False)
# right: sketch of arms and gun
x0 = 450
f.line(x0 - 20, 50, x0 - 20, 440, stroke='line')
f.text(x0, 60, 'What it looks like', size=13, weight=700, mono=False)
# body
f.circle(560, 120, 20, fill='p', stroke='p')
f.rect(540, 145, 40, 110, fill='p', stroke='p', op=.25, r=12)
# gun
f.rect(600, 196, 220, 16, fill='c', stroke='c', op=.55, r=4)
f.rect(612, 210, 18, 34, fill='c', stroke='c', op=.55, r=3)
f.circle(820, 204, 4, fill='a', stroke='a')
f.text(800, 188, 'Muzzle', size=11, fill='a', mono=False)
# right arm: shoulder 575,160 -> elbow 600,235 -> hand 620,226 (grip)
f.path('M 575 160 L 596 236 L 621 222', stroke='ink', sw=5)
f.circle(621, 222, 5, fill='ok', stroke='ok')
f.text(560, 290, 'right hand: animated,', size=11.5, fill='mute', mono=False)
f.text(560, 306, 'gun is its child', size=11.5, fill='mute', mono=False)
# left arm via IK: shoulder 548,160 -> elbow 610,180 -> hand on grip 720,206
f.path('M 548 160 L 640 170 L 720 200', stroke='g', sw=5)
f.circle(720, 200, 7, fill='none', stroke='g', sw=2.5)
f.text(700, 240, 'LeftHandGrip', size=11.5, fill='g', weight=700)
f.text(676, 258, 'IK bends shoulder', size=11.5, fill='mute', mono=False)
f.text(676, 274, 'and elbow to reach it', size=11.5, fill='mute', mono=False)
f.text(x0, 350, 'Two Bone IK solves the elbow for you: you only say', size=12.5, fill='mute', mono=False)
f.text(x0, 370, 'where the hand must end up.', size=12.5, fill='mute', mono=False)
f.text(x0, 400, 'Swap the rifle for a pistol and only LeftHandGrip', size=12.5, fill='mute', mono=False)
f.text(x0, 420, 'moves; the arm follows by itself.', size=12.5, fill='mute', mono=False)
f.save('c1-weapon-rig')
