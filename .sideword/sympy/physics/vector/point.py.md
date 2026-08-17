---
style: plain
---

## Point.__init__ {doc}
Initialization of a Point object. 

## Point._pdict_list {doc}
Returns a list of points that gives the shortest path with respect
        to position, velocity, or acceleration from this point to the provided
        point.

        Parameters
        ==========
        other : Point
            A point that may be related to this point by position, velocity, or
            acceleration.
        num : integer
            0 for searching the position tree, 1 for searching the velocity
            tree, and 2 for searching the acceleration tree.

        Returns
        =======
        list of Points
            A sequence of points from self to other.

        Notes
        =====

        It isn't clear if num = 1 or num = 2 actually works because the keys to
        ``_vel_dict`` and ``_acc_dict`` are :class:`ReferenceFrame` objects which
        do not have the ``_pdlist`` attribute.

        

## Point.vel#if:not (frame in self._vel_dict)/while:queue {trail}
BFS to find nearest point

## Point.vel#if:not (frame in self._vel_dict)/while:queue/if:node not in visited/for:neighbor, neighbor_pos in node._pos_dict.items()/try~1/call:neighbor_pos.express/arg:frame {trail}
Checks if pos vector is valid

## Point.vel#if:not (frame in self._vel_dict)/while:queue/if:node not in visited/for:neighbor, neighbor_pos in node._pos_dict.items()/try~2/assign:neighbor_velocity {trail}
Checks if point has its vel defined in req frame
