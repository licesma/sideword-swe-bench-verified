---
style: plain
---

## <module> {doc}

====
Pong
====

A Matplotlib based game of Pong illustrating one way to write interactive
animations that are easily ported to multiple backends.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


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

## <module>#if:fig.canvas.manager.key_press_handler_id is not None {lead}
disable the default key bindings

## on_redraw {lead}
reset the blitting background on redraw

## start_anim {lead}
bootstrap after the first draw
