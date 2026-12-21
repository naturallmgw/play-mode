from svg import Fig
f = Fig(900, 370)
f.text(20, 28, 'Joints tie Rigidbodies together; a ragdoll is a body made of them', size=15, weight=700, mono=False)
joints = [('Hinge', 'turns around one axis', 'door, lever, swinging sign', 'p'),
          ('Spring', 'pulls back to a distance', 'bouncy platform, rope segment', 'w'),
          ('Fixed', 'glued until it breaks', 'planks that snap off', 'a'),
          ('Character', 'limited twist and swing', 'ragdoll shoulders, hips', 's')]
for i,(n,d,u,c) in enumerate(joints):
    x = 20 + i*215
    f.rect(x, 50, 200, 80, fill=c, stroke=c, op=.13, r=10)
    f.text(x+14, 74, n + ' Joint', size=13, weight=700, fill=c, mono=False)
    f.text(x+14, 96, d, size=11, mono=False)
    f.text(x+14, 115, u, size=11, fill='mute', mono=False)
# alive vs ragdoll
def figure(cx, cy, col, slump):
    parts = [(0,-60,0,-20),(0,-20,-18 if not slump else -30, 20 if not slump else 10),(0,-20,18 if not slump else 25, 20 if not slump else 15),(0,-55,-25 if not slump else -35,-30 if not slump else -50),(0,-55,25 if not slump else 40,-30 if not slump else -15)]
    for x1,y1,x2,y2 in parts:
        f.line(cx+x1, cy+y1, cx+x2, cy+y2, stroke=col, sw=4)
    f.circle(cx, cy-72, 11, fill=col, stroke=col)
figure(140, 280, 'p', False)
f.text(140, 320, 'Alive: Animator drives the bones;', size=11, anchor='middle', mono=False)
f.text(140, 336, 'every limb Rigidbody is kinematic', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(260, 245, 360, 245, stroke='bad')
f.text(310, 235, 'dies', size=11, anchor='middle', fill='bad', mono=False)
f.add('<g transform="rotate(70 470 265)">')
figure(470, 280, 'bad', True)
f.add('</g>')
f.text(470, 320, 'Ragdoll: Animator off, bodies', size=11, anchor='middle', mono=False)
f.text(470, 336, 'non-kinematic, force at the hit', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(395, 215, 435, 240, stroke='a')
f.text(385, 205, 'shot force', size=10.5, anchor='end', fill='a', mono=False)
f.text(620, 175, 'One collider and Rigidbody per bone:', size=12, weight=700, mono=False)
for i,l in enumerate(['hips (the root), spine, head', 'upper and lower arms', 'upper and lower legs', 'joints only between neighbours', 'total mass about the character\u2019s']):
    f.text(620, 200+i*22, '\u2022 ' + l, size=11, mono=False)
f.save('p9-ragdoll')
