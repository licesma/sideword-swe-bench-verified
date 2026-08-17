---
style: plain
---

## <module> {doc}

**Contains**

* refraction_angle
* fresnel_coefficients
* deviation
* brewster_angle
* critical_angle
* lens_makers_formula
* mirror_formula
* lens_formula
* hyperfocal_distance
* transverse_magnification


## refractive_index_of_medium {doc}

    Helper function that returns refractive index, given a medium
    

## refraction_angle#try~1 {lead}
check if an incidence angle was supplied instead of a ray

## refraction_angle#assign:return_ray {lead}
Treat the incident as ray below
A flag to check whether to return Ray3D or not

## refraction_angle#if:plane is not None {lead}
If plane is provided, get direction ratios of the normal
to the plane from the plane else go with `normal` param.

## refraction_angle#if:plane is not None/if:isinstance(incident, Ray3D) {lead}
If we have the plane, we can get the intersection
point of incident ray and the plane and thus return
an instance of Ray3D.

## refraction_angle#assign:eta {trail}
Relative index of refraction

## refraction_angle#assign:mag_incident {lead}
Calculating magnitude of the vectors

## refraction_angle#assign:_incident {lead}
Converting vectors to unit vectors by dividing
them with their magnitudes

## refraction_angle#assign:c1 {trail}
cos(angle_of_incidence)

## refraction_angle#assign:cs2 {trail}
cos(angle_of_refraction)**2

## refraction_angle#if:cs2.is_negative {trail}
This is the case of total internal reflection(TIR).

## refraction_angle#assign:drs~2 {lead}
Multiplying unit vector by its magnitude
