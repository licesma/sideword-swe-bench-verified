---
style: plain
---

## default_color_schemes {trail}
defined at the bottom of this file

## ColorScheme._interpret_args#assign:f_str {lead}
prepare the error message for lambdification failure

## ColorScheme._interpret_args#if:len(atoms) == 1 {lead}
try to lambdify args

## ColorScheme._interpret_args#if:len(lists) == 0 {lead}
try to intrepret any given color information

## ColorScheme._fill_in_vars#assign:vars {lead}
when vars are given explicitly, any vars
not given are marked 'unbound' as to not
be accidentally used in an expression

## ColorScheme._fill_in_vars#if:len(args) == 1 {lead}
interpret as t

## ColorScheme._fill_in_vars#if:len(args) == 1/elif:len(args) == 2 {lead}
interpret as u,v

## ColorScheme._fill_in_vars#if:len(args) == 1/elif:len(args) >= 3 {lead}
interpret as x,y,z

## ColorScheme._fill_in_vars#if:len(args) == 1/elif:len(args) >= 3/if:args[0] is not None {lead}
allow some of x,y,z to be
left unbound if not given

## ColorScheme._fill_in_vars#if:len(args) == 1/elif:len(args) >= 3/if:len(args) >= 4 {lead}
interpret the rest as t

## ColorScheme._fill_in_vars#if:len(args) == 1/elif:len(args) >= 3/if:len(args) >= 4/if:len(args) >= 5 {lead}
...or u,v

## ColorScheme._test_color_function#try/except:Exception/pass {trail}
color function probably not valid at 0,0,0,0,0

## ColorScheme.apply_to_curve {doc}

        Apply this color scheme to a
        set of vertices over a single
        independent variable u.
        

## ColorScheme.apply_to_curve#for:_u in range(len(u_set))~1 {lead}
calculate f() = r,g,b for each vert
and find the min and max for r,g,b

## ColorScheme.apply_to_curve#for:_u in range(len(u_set))~2 {lead}
scale and apply gradient

## ColorScheme.apply_to_curve#for:_u in range(len(u_set))~2/if:cverts[_u] is not None/for:_c in range(3)/assign:cverts[_u][_c] {lead}
scale from [f_min, f_max] to [0,1]

## ColorScheme.apply_to_curve#for:_u in range(len(u_set))~2/if:cverts[_u] is not None/assign:cverts[_u] {lead}
apply gradient

## ColorScheme.apply_to_surface {doc}

        Apply this color scheme to a
        set of vertices over two
        independent variables u and v.
        

## ColorScheme.apply_to_surface#for:_u in range(len(u_set))~1 {lead}
calculate f() = r,g,b for each vert
and find the min and max for r,g,b

## ColorScheme.apply_to_surface#for:_u in range(len(u_set))~2 {lead}
scale and apply gradient

## ColorScheme.apply_to_surface#for:_u in range(len(u_set))~2/for:_v in range(len(v_set))/if:cverts[_u][_v] is not None/for:_c in range(3) {lead}
scale from [f_min, f_max] to [0,1]

## ColorScheme.apply_to_surface#for:_u in range(len(u_set))~2/for:_v in range(len(v_set))/if:cverts[_u][_v] is not None/assign:cverts[_u][_v] {lead}
apply gradient
