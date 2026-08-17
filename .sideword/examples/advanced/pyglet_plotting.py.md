---
style: plain
---

## <module> {doc}

Plotting Examples

Suggested Usage:    python -i pyglet_plotting.py


## main#assign:axes_options {lead}
toggle axes visibility with F5, colors with F6

## main#assign:axes_options {post}
axes_options = 'colored=false; overlay=false; stride=(1.0, 0.5, 0.5)'

## main.mirrored_saddles_saveimage#call:sleep {lead}
although the calculation is complete,
we still need to wait for it to be
rendered, so we'll sleep to be sure.

## main.polar_flower#assign:p[8].color/item:( 0.8, 0.8, 0.8)/item:0.8~1 {trail}
z is used for t

## main.cylindrical_hyperbola#assign:p[10] {lead}
(note that polar is an alias for cylindrical)

## main.torus#assign:a, b/item:1 {trail}
radius, thickness

## main.warped_torus#assign:a, b/item:2 {trail}
radius, thickness

## main.multistep_gradient#assign:gradient {lead}
p[1] = exp(-x**2-y**2+(x*y)/4), [-1.7,1.7,100], [-1.7,1.7,100], 'style=solid'
p[1] = 5*x*y*exp(-x**2-y**2), [-2,2,100], [-2,2,100]

## main.multistep_gradient#assign:p[1].color/item:[None, None, z]/item:None~1 {post}
p[1].color = 'zfade'
p[1].color = 'zfade3'

## main.gradient_vectors.gradient_vectors_inner.draw_gradient_vectors {doc}

                Create a function which draws vectors
                representing the gradient of f.
                

## main.gradient_vectors.gradient_vectors_inner.draw_gradient_vectors.draw_arrow {doc}

                    Draw a single vector.
                    

## main.gradient_vectors.gradient_vectors_inner.draw_gradient_vectors.draw {doc}

                    Iterate through the calculated
                    vectors and draw them.
                    

## main#call:example/arg:0 {trail}
0 - 15 are defined above
