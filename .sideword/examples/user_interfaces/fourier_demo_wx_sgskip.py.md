---
style: plain
---

## <module> {doc}

===============
Fourier Demo WX
===============



## Knob {doc}

    Knob - simple class with a "setKnob" method.
    A Knob instance is attached to a Param instance, e.g., param.attach(knob)
    Base class is for documentation purposes.
    

## Param {doc}

    The idea of the "Param" class is that some parameter in the GUI may have
    several knobs that both control it and reflect the parameter's state, e.g.
    a slider, text, and dragging can all change the value of the frequency in
    the waveform of this example.
    The class allows a cleaner way to update/"feedback" to the other knobs when
    one is being changed.  Also, this class handles min/max constraints for all
    the knobs.
    Idea - knob list - in "set" method, knob object is passed as well
      - the other knobs in the knob list have a "set" method which gets
        called for the others.
    

## SliderGroup.__init__#call:self.slider.SetRange {lead}
self.slider.SetMax(param.maximum*1000)

## FourierDemoFrame.__init__#call:self.createCanvas {lead}
create the GUI elements

## FourierDemoFrame.__init__#assign:sizer {lead}
place them in a sizer for the Layout

## FourierDemoFrame.createCanvas#call:self.f0.attach {lead}
Not sure I like having two params attached to the same Knob,
but that is what we have here... it works but feels kludgy -
although maybe it's not too bad since the knob changes both params
at the same time (both f0 and A are affected during a drag)

## FourierDemoFrame.mouseMotion#if:x is None {trail}
outside the axes

## FourierDemoFrame.createPlots#assign:self.subplot1, self.subplot2 {lead}
This method creates the subplots, waveforms and labels.
Later, when the waveforms or sliders are dragged, only the
waveform data will be updated (not here, but below in setKnob).

## FourierDemoFrame.createPlots#call:self.subplot1.set_title {lead}
Set some plot attributes

## FourierDemoFrame.setKnob#assign:x1, y1, x2, y2 {lead}
Note, we ignore value arg here and just go by state of the params

## FourierDemoFrame.setKnob#call:self.lines[0].set {lead}
update the data of the two waveforms

## FourierDemoFrame.setKnob#call:self.canvas.draw {lead}
make the canvas draw its contents again with the new data
