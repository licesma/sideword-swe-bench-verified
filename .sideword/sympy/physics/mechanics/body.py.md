---
style: plain
---

## Body {lead}
XXX: We use type:ignore because the classes RigidBody and Particle have
inconsistent parallel axis methods that take different numbers of arguments.

## Body.__init__#if:central_inertia is None and mass is not None {lead}
If user passes masscenter and mass then a particle is created
otherwise a rigidbody. As a result a body may or may not have inertia.

## Body.x {doc}
The basis Vector for the Body, in the x direction. 

## Body.y {doc}
The basis Vector for the Body, in the y direction. 

## Body.z {doc}
The basis Vector for the Body, in the z direction. 

## Body.apply_force#if:not isinstance(point, Point)/if:point is None/assign:point {trail}
masscenter
