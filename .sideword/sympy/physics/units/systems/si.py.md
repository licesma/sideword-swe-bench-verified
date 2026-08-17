---
style: plain
---

## <module> {doc}

SI unit system.
Based on MKSA, which stands for "meter, kilogram, second, ampere".
Added kelvin, candela and mole.



## dimsys_SI#arg:[ temperature, amount_of_substance, luminous_intensity, ]/item:temperature {lead}
Dimensional dependencies for other base dimensions:

## <module>#call:SI.set_quantity_scale_factor~5 {lead}
MKSA extension to MKS: derived units

## <module>#call:SI.set_quantity_dimension~3 {lead}
katal is the SI unit of catalytic activity

## <module>#call:SI.set_quantity_dimension~4 {lead}
gray is the SI unit of absorbed dose

## <module>#call:SI.set_quantity_dimension~5 {lead}
becquerel is the SI unit of radioactivity

## <module>#call:SI.set_quantity_dimension~6 {lead~1}
\### CONSTANTS ####

## <module>#call:SI.set_quantity_dimension~6 {lead~2}
elementary charge
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~7 {lead}
Electronvolt
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~8 {lead}
Avogadro number
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~9 {lead}
Avogadro constant

## <module>#call:SI.set_quantity_dimension~10 {lead}
Boltzmann constant
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~11 {lead}
Stefan-Boltzmann constant
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~12 {lead}
Atomic mass
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~13 {lead}
Molar gas constant
REF: NIST SP 959 (June 2019)

## <module>#call:SI.set_quantity_dimension~14 {lead}
Faraday constant

## <module>#call:SI.set_quantity_dimension~15 {lead}
Josephson constant

## <module>#call:SI.set_quantity_dimension~16 {lead}
Von Klitzing constant

## <module>#call:SI.set_quantity_dimension~17 {lead}
Acceleration due to gravity (on the Earth surface)

## <module>#call:SI.set_quantity_dimension~18 {lead}
magnetic constant:

## <module>#call:SI.set_quantity_dimension~19 {lead}
electric constant:

## <module>#call:SI.set_quantity_dimension~20 {lead}
vacuum impedance:

## <module>#call:SI.set_quantity_dimension~21 {lead}
Coulomb's constant:

## <module>#call:SI.set_quantity_dimension~26 {lead}
Other convenient units and magnitudes

## <module>#call:SI.set_quantity_dimension~28 {lead}
Fundamental Planck units:

## <module>#call:SI.set_quantity_dimension~33 {lead}
Derived Planck units:

## <module>#call:SI.set_quantity_dimension~48 {lead}
Older units for radioactivity

## <module>#for:_scale_factor, _dimension in zip( SI._quantity_scale_factors.values(), SI._quantity_dimension_map.values() ) {lead}
check that scale factors are the right SI dimensions:

## <module>#for:_scale_factor, _dimension in zip( SI._quantity_scale_factors.values(), SI._quantity_dimension_map.values() )/if:dimex != 1/if:not DimensionSystem.equivalent_dims(_dimension, Dimension(dimex)) {lead}
XXX: equivalent_dims is an instance method taking two arguments in
addition to self so this can not work:
