# Staging, cameras and acting

## Directions (read this before placing anything)
Units are studs; a character is a little over 5 tall and its face is at about z 4.6.

| | |
|---|---|
| `yaw=0` | faces +y, toward the normal camera |
| `yaw=-90` / `yaw=90` | faces +x / faces -x |
| camera `az=0` | camera on the +y side |
| camera `az=-90` / `az=90` | camera on the +x side / the -x side |
| on screen, from `az=0` | +x is on the **left** |

**For a face, put the camera's `az` within 25 degrees of the character's `yaw`.** Helmets and shoulder armour hide the
face from the side.

**Check what stands between.** When two characters face each other, a frontal close-up from more than the gap between
them puts the camera inside or behind the other one. Use a distance of 5 to 6, `fov=52`, and `az` about 50 degrees
(toward the character's front) instead. If that character holds something out, stay at 9 or more, or the prop fills the
picture.

## Framing for vertical video
The picture is narrow: at `fov=45` the visible width is about 0.47 x the distance.
| Shot | Distance | Target height |
|---|---|---|
| Close-up | 7 to 9 | 4.2 |
| One character, full body | 13 to 15 | 3.8 |
| Two characters 3 studs apart | 14 to 15 | 4.0 |
| Hero and creature | 26 to 42 | 4 to 9 |

## Camera habits
- Use the `cam()` helper from the template: every shot pushes in or circles a little and never sits still.
- Cut every 1 to 2 seconds. A shot over 3 seconds needs something new happening in it.
- Alternate close and wide, and change the angle by 30 degrees or more at each cut.
- `crash=0.4` starts further away and slams in: use it for arrivals. `follow=actor` rides along with a run.
- Shake only on impacts, for 0.2 to 0.5 s, `amp` about 0.012.
- Negative `el` looks up (makes things big); positive looks down.

## Acting
- Change a face on the action that causes it, and at least once in any shot over a second.
- Faces: angry blank blushing cry dizzy evil furious grin happy joy love neutral pain sad scream shock sleep smug sob
  sus talk teary terror worried.
- Anticipation, action, settle: lean back before a swing, hold the hit for a moment, then recover.
- Keep something moving: a light tremble when scared, breathing when calm.
- Named poses: point, tada, shrug, hips, facepalm, think, arms_crossed, hands_on_head, hands_on_face, cover, wave.

| Call | What it does |
|---|---|
| `A.pose(a, t, name_or_dict, face=)` | strike a pose; a dict sets channels such as `rarm.swing` (90 = straight ahead, 180 = up) |
| `a.move(t, dur, {channel: value})` | move channels smoothly |
| `a.face(t, name)` | swap the face |
| `A.look(a, t, turn=, nod=, scene=S)` | turn the head; keep `turn` under 20 in close-ups and set it back to 0 |
| `W.walk(a, t, x, y, scene=S, gait=)` | walk, run or scurry there; **returns the arrival time**, so plan from it |
| `W.turn(a, t, yaw, scene=S)` | turn on the spot |
| `J.hop(a, t, height=, scene=S)` | a startled or happy hop |
| `FL.fall_back(a, t, scene=S)` / `FL.get_up(a, t, scene=S)` | knocked flat, about 5 studs of room behind / back up, returns the time |
| `a.layers.append(fn)` | add offsets every frame, for trembles or flying through the air |
| `a.held = [[prop, t0, t1], ...]` | what the right hand holds and when |
| `S.effect(t, "dust" or "sparkle" or "impact", pos=...)` | puffs, glints, hits. Dust is solid white: keep `size` at 0.8 or less near people |

## Checklist for the preview
Open every overview page and check each shot:
- [ ] Something big moves in the first second.
- [ ] No words on the screen anywhere.
- [ ] The face that matters is visible, not cropped, not behind an arm, horn or helmet.
- [ ] Nobody seen only from behind unless the shot is about what they are facing.
- [ ] Nothing fills the frame by accident (a black or single-colour frame means the camera is inside something).
- [ ] Characters do not overlap, sink into the floor or stand inside props.
- [ ] Held things are in the hand, and gone when they should be.
- [ ] Dust does not hide the action.
- [ ] The story is clear from the pictures alone. Describe it from the overview without looking at the plan; if you
      can't, fix the beat that failed.
