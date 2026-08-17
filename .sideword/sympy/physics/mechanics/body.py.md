---
style: plain
---

## Body.__init__#if:central_inertia is None and mass is not None {lead}
If user passes masscenter and mass then a particle is created
otherwise a rigidbody. As a result a body may or may not have inertia.

## Body.apply_force#if:not isinstance(point, Point)/if:point is None/assign:point {trail}
masscenter
