---
name: contact-frame
description: Makes an impact in a 3D animation read as a real hit by timing the gap, the first touch and the reaction around one frame, with the highlight, the shake and the impact sound triggered together. Use whenever a collision, hammer strike, latch, lock, clutch engagement or part seating is animated in code (three.js, Blender Python, Remotion or similar), and whenever a hit looks soft, floaty, mistimed or out of sync, even if the request is only "make it land" or "it has no weight".
license: MIT
---

# Contact frame

A hit reads as real when the viewer sees a gap, then the first touch, then a reaction. Time everything from the first frame of touch.

## Steps

Copy this checklist into your reply and tick it off as you go.

- [ ] 1. Take the contact time from the motion: the moment the gap reaches zero. Use that one time for the motion and for everything that reacts to the hit.
- [ ] 2. Before contact, show the receiving part and the last gap. The two faces start apart and move toward each other.
- [ ] 3. Bring the camera into position first and hold it on a fixed reference.
- [ ] 4. On the first frame of touch, trigger together: the impact sound, a local highlight on the metal, and a shake that decays fast along the direction of force. At 30 fps try 3 to 5 frames; at other frame rates convert by duration.
- [ ] 5. Keep the main subject, the captions and unrelated background steady.
- [ ] 6. After contact, supports and springs may recoil and decay. Locking faces stay closed. Wait for the recoil to settle before the camera moves on.
- [ ] 7. Check the last frame with a gap, the frame of first touch and the frame after, at normal speed and at half speed.

## What goes wrong, and the fix

**Parts arrive before their sound.** Trigger on the gap reaching zero.

**The two faces are already close together before the first hit, with no back-off.** Add the back-off motion. When there is no room to back off, or no real contact, go back to the model and change the positions.

**The camera turns to the next part as a part hits its stop, and the camera move swallows the aftershock.** Bring the camera into position first, lock a fixed reference, and turn only after the recoil has decayed. In one case the stop was held two more frames.

**Everything shakes.** Only what takes the force moves. On the contact frame the seams light up and the frame rebounds along the direction of force for a few frames (5 in one of our reels), while the subject the viewer is following stays stable.

**A lock that bounces.** After the gap reaches zero it does not reopen in the frames that follow.

**A fast closing doubles fine detail.** When a frame is rendered with several exposures, a fast closing can double a detail such as a nameplate. Render the contact frame with a single exposure.

**Something is in the way.** When a moving part covers the receiving part as it passes over it, fade its face, keep its edge, and restore it before contact. When a scale or caption covers a part that is still moving, delay it until the part has cleared.

**A hit where nothing touches.** A transfer with no contact, such as an induction coupling across an air gap, keeps its gap visible and gets no impact. Keep hits for faces that really meet.

## Verify

1. Find three frames for every contact: the last one with a gap, the first touch, the one after.
2. Before a collision there is relative motion: the parts move toward each other first.
3. The shake decays along the direction of force. Locking faces do not reopen. The main subject and the captions are not covered by a flash, a trail or a full-frame shake.
4. At half speed, rule out a second opening and exposure ghosting.
5. Re-check on the encoded picture.
6. Write "not checked" for anything not actually watched or heard. A build that finished is not a pass.
