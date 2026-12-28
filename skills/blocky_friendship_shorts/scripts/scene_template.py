"""Starter scene: copy to bounce/scenes/<name>.py and replace the beats.

A guard spots a stranger, gets ready for trouble, and is handed a cookie. No captions, no narration.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A, walk as W, jump as J, fall as FL  # noqa

DUR = 30.0              # upper limit; the real length is set at the end
MUSIC = "jig"
SFX = []


def sfx(t, name, gain=1.0):
    SFX.append((round(t, 3), name, gain))


def build():
    del SFX[:]
    S = anim.Scene("friends", duration=DUR, set_name="castle")
    S.no_holes = True
    hero = S.actor("hero", avatar="jax", x=-2.0, y=0.0, yaw=-90)
    guest = S.actor("guest", avatar="dad", x=9.0, y=0.0, yaw=90)
    hero.worn, guest.worn = "knight", "sailor"

    # ---------------------------------------------------------------- helpers
    count = [0]

    def cam(t, tx, tz, dist, az, el=2.0, ty=0.0, fov=45.0, push=0.14, dur=1.5, orbit=None, follow=None, crash=0.0):
        """Cut to a camera that pushes in and circles a little. Returns it, for shakes."""
        count[0] += 1
        orbit = (8.0 if count[0] % 2 else -8.0) if orbit is None else orbit
        c = S.cut(t, tx=tx, ty=ty, tz=tz, dist=dist * (1 + crash), az=az - orbit / 2, el=el, fov=fov)
        lead = 0.22 if crash else 0.0
        if crash:
            c.move(t, lead, dist=dist)
        c.move(t + lead, dur, dist=dist * (1 - push), az=az + orbit / 2)
        c.layer(anim.drift(t + lead + dur, dist=-0.02 * dist, az=0.25 * orbit))
        if follow is not None:
            c.follow(follow, lag=0.06)
        return c

    def tremble(a, t0, t1, amp=2.5, hz=13.0):
        def lay(_a, t):
            if not t0 <= t <= t1:
                return {}
            s = amp * math.sin(2 * math.pi * hz * t)
            return {"torso.roll": s, "head.tilt": -0.8 * s}
        a.layers.append(lay)

    REST = {"rarm.swing": 0, "rarm.raise": 8, "larm.swing": 0, "larm.raise": 8, "torso.pitch": 0, "head.nod": 0}

    # ---------------------------------------------------------------- 1. a stranger runs in (hook)
    A.pose(hero, 0.0, dict(REST), face="sleep")
    A.pose(guest, 0.0, dict(REST), face="joy")
    t_in = W.walk(guest, 0.05, 2.2, 0.0, scene=S, gait="run")
    cam(0.0, 0.0, 3.8, 14.0, -20.0, dur=t_in, follow=guest)
    sfx(0.1, "yell", 0.7)

    # ---------------------------------------------------------------- 2. the guard wakes up and gets ready
    t = t_in + 0.1
    hero.face(t, "shock")
    J.hop(hero, t, height=0.9, scene=S)
    c = cam(t, -1.7, 4.2, 8.0, -38.0, el=-2.0, dur=1.3, crash=0.4)
    C.shake(c, t, t + 0.2, amp=0.01)
    sfx(t, "gasp", 0.9)
    hero.held = [["sword", t + 0.5, 99.0]]
    A.pose(hero, t + 0.55, {"rarm.swing": 80, "rarm.raise": 12, "torso.pitch": 6}, face="angry")
    sfx(t + 0.55, "sword_ring", 0.8)
    t += 1.4

    # ---------------------------------------------------------------- 3. the stranger holds out a cookie
    guest.held = [["cookie_big", t - 0.05, 99.0]]
    A.pose(guest, t, {"rarm.swing": 88, "rarm.raise": 0, "torso.pitch": 4}, face="worried")
    tremble(guest, t, t + 1.2, amp=1.6)
    cam(t, 1.5, 4.0, 8.5, 32.0, el=-1.0, dur=1.2)
    guest.face(t + 0.6, "happy")
    S.effect(t + 0.6, "sparkle", pos=(0.4, 0.8, 6.6), size=0.5)
    sfx(t + 0.6, "twinkle", 0.8)
    t += 1.3

    # ---------------------------------------------------------------- 4. friends
    hero.held[0][2] = t
    A.pose(hero, t - 0.05, dict(REST), face="blank")
    W.turn(hero, t, -35, scene=S)
    W.turn(guest, t, 35, scene=S)
    cam(t, 0.1, 4.0, 18.0, 0.0, dur=1.8)
    A.pose(hero, t + 0.45, "tada", face="joy")
    guest.face(t + 0.45, "joy")
    J.hop(hero, t + 0.5, height=0.8, scene=S)
    sfx(t + 0.5, "twinkle", 0.9)
    hero.face(t + 1.2, "love")

    S.duration = t + 1.9
    return S
