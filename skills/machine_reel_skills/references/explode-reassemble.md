---
name: explode-reassemble
description: Animates a 3D exploded view that opens a machine in layers, puts the parts back in order of assembly dependency and then runs one working cycle, so the order and the seats can be followed at normal speed. Use whenever an exploded view, teardown, disassembly or "take it apart and put it back" is animated in code, and whenever the reassembly is too fast to follow, parts return all at once, or the camera competes with the parts for attention.
license: MIT
---

# Explode and reassemble

Explode fast. Put it back so the order can be seen. Then run it.

## Steps

Copy this checklist into your reply and tick it off as you go.

- [ ] 1. Build the assembled state and each group's seat first. Save every group's local position and orientation from the fully assembled state.
- [ ] 2. For each group write: the parts in it, its parent, its shaft or guide face, its seat, and which goes in first.
- [ ] 3. Choose each extraction axis and rotation center from interference and assembly dependency.
- [ ] 4. Explode: tighten briefly, explode in layers, and hold a beat to see the whole.
- [ ] 5. Move the camera around the main subject and through real gaps. Start the reassembly only after the camera is clear.
- [ ] 6. Reassemble by dependency: supports first, then transfer parts, then locking parts.
- [ ] 7. Give every beat four things: the part that receives it, a direction of travel, a seating sound, and a short hold.
- [ ] 8. The first seating shows the full travel. Later ones can come at shorter intervals. At a stop, only elastic parts swing back.
- [ ] 9. Ease the camera at the key contact. Put the seating sound on the contact frame.
- [ ] 10. Check that the reset pose matches the original assembled state, then run one normal working cycle.

## What goes wrong, and the fix

**Parts that all return at once cannot be followed.** When every group starts back just as the camera finishes its pass, the camera and the parts compete for attention and the viewer cannot see how the parts go back. Tighten briefly, explode, hold the whole view, move around to the key part and through the gaps. Begin the assembly only after the last pass.

**Beats.** One of our machines goes back in three beats over about 6.3 seconds. The inner fins and pipes seat first. The side frame and top cover close around them. The filter slides in along its rail and latches. The camera can be bold on the way and has to let the viewer see at each contact.

**Slow, then faster.** Three similar groups took 19, 15 and 10 frames. The first shows the direction; the next two speed up along the same guide.

**Those numbers are that machine's solution.** Order a new machine by its own connection constraints, and allocate the time by the number of actions a viewer can tell apart.

**Taking it apart explains structure, not cause.** Show disassembly and operation separately, so the viewer does not take the direction of disassembly for the direction of work. If the viewer can only answer "what is inside", a shot of cause and effect is still missing.

**Real geometry where it matters.** Wherever the camera passes, or a part hides the main subject, carries force, seals, guides flow or is assembled, build the real geometry and the gaps. Repeated parts can be instanced.

**Say what is simplified.** When the disassembly is a teaching simplification, say what it covers.

## Verify

1. From the assembled state, each group's original place can be recognized. Once spread, the part being explained can be found.
2. While the camera passes through, the main subject is still recognizable and sharp.
3. Sound off, at normal speed: say the order, what each group moves along, and where it locks.
4. Pause before and after each contact: the hole, the shaft, the guide face can be pointed to. The camera does not pass through a solid face.
5. At half speed, check the seats, misalignment, occlusion and parts passing through each other.
6. The machine ends in the correct assembled state and runs normally.
7. If it can only be understood in slow motion, keep adjusting.
8. Write "not checked" for anything not actually watched or heard.
