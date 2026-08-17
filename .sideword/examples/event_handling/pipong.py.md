---
style: plain
---

## <module> {doc}

======
Pipong
======

A Matplotlib based game of Pong illustrating one way to write interactive
animation which are easily ported to multiple backends
pipong.py was written by Paul Ivanov <http://pirsquared.org>


## Puck.update#if:self.x < fudge {lead}
probably cleaner with something like...

## Puck.update#if:self.y < -1 + fudge or self.y > 1 - fudge/assign:self.vy~2 {lead}
add some randomness, just to make it interesting

## Game.ax {lead}
create the initial line

## Game.__init__#assign:pA, {lead}
pads

## Game.x {lead}
distractors

## Game.__init__#assign:self.centerline, {lead}
center line

## Game.puckdisp {lead}
puck (s)

## Game.inst {trail}
show instructions from the beginning

## Game.draw#call:self.canvas.restore_region {lead}
restore the clean slate background

## Game.draw#if:self.distract {lead}
show the distractors

## Game.draw#if:self.on {lead}
pucks and pads

## Game.draw#if:self.on/for:puck in self.pucks/if:puck.update(self.pads)/call:self.pads[0].disp.set_label {lead}
we only get here if someone scored

## Game.draw#call:self.canvas.blit {lead}
just redraw the axes rectangle

## Game.draw#if:self.cnt == 50000/call:print {lead}
just so we don't get carried away
