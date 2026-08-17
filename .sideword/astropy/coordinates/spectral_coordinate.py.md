---
style: numpy
---

## DEFAULT_DISTANCE {lead}
Default distance to use for target when none is provided

## __doctest_skip__ {lead}
We don't want to run doctests in the docstrings we inherit from Quantity

## _apply_relativistic_doppler_shift {doc}

    Given a `SpectralQuantity` and a velocity, return a new `SpectralQuantity`
    that is Doppler shifted by this amount.

    Note that the Doppler shift applied is the full relativistic one, so
    `SpectralQuantity` currently expressed in velocity and not using the
    relativistic convention will temporarily be converted to use the
    relativistic convention while the shift is applied.

    Positive velocities are assumed to redshift the spectral quantity,
    while negative velocities blueshift the spectral quantity.
    

## _apply_relativistic_doppler_shift#assign:squantity {lead}
NOTE: we deliberately don't keep sub-classes of SpectralQuantity intact
since we can't guarantee that their metadata would be correct/consistent.

## _apply_relativistic_doppler_shift#if:squantity.unit.is_equivalent(u.m) {trail}
wavelength

## _apply_relativistic_doppler_shift#if:squantity.unit.is_equivalent(u.m)/elif:squantity.unit.is_equivalent(KMS) {trail}
velocity

## update_differentials_to_match {doc}

    Given an original coordinate object, update the differentials so that
    the final coordinate is at the same location as the original coordinate
    but co-moving with the velocity reference object.

    If preserve_original_frame is set to True, the resulting object will be in
    the frame of the original coordinate, otherwise it will be in the frame of
    the velocity reference.
    

## update_differentials_to_match#if:"obstime" in velocity_reference.frame_attributes and hasattr( original, "obstime" ) {lead}
If the reference has an obstime already defined, we should ignore
it and stick with the original observer obstime.

## update_differentials_to_match#assign:original_icrs {lead}
We transform both coordinates to ICRS for simplicity and because we know
it's a simple frame that is not time-dependent (it could be that both
the original and velocity_reference frame are time-dependent)

## attach_zero_velocities {doc}

    Set the differentials to be stationary on a coordinate object.
    

## SpectralCoord {doc}

    A spectral coordinate with its corresponding unit.

    .. note:: The |SpectralCoord| class is new in Astropy v4.1 and should be
              considered experimental at this time. Note that we do not fully
              support cases where the observer and target are moving
              relativistically relative to each other, so care should be taken
              in those cases. It is possible that there will be API changes in
              future versions of Astropy based on user feedback. If you have
              specific ideas for how it might be improved, please  let us know
              on the `astropy-dev mailing list`_ or at
              http://feedback.astropy.org.

    Parameters
    ----------
    value : ndarray or `~astropy.units.Quantity` or `SpectralCoord`
        Spectral values, which should be either wavelength, frequency,
        energy, wavenumber, or velocity values.
    unit : unit-like
        Unit for the given spectral values.
    observer : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`, optional
        The coordinate (position and velocity) of observer. If no velocities
        are present on this object, the observer is assumed to be stationary
        relative to the frame origin.
    target : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`, optional
        The coordinate (position and velocity) of target. If no velocities
        are present on this object, the target is assumed to be stationary
        relative to the frame origin.
    radial_velocity : `~astropy.units.Quantity` ['speed'], optional
        The radial velocity of the target with respect to the observer. This
        can only be specified if ``redshift`` is not specified.
    redshift : float, optional
        The relativistic redshift of the target with respect to the observer.
        This can only be specified if ``radial_velocity`` cannot be specified.
    doppler_rest : `~astropy.units.Quantity`, optional
        The rest value to use when expressing the spectral value as a velocity.
    doppler_convention : str, optional
        The Doppler convention to use when expressing the spectral value as a velocity.
    

## SpectralCoord.__new__#if:target is not None and observer is not None {lead}
There are two main modes of operation in this class. Either the
observer and target are both defined, in which case the radial
velocity and redshift are automatically computed from these, or
only one of the observer and target are specified, along with a
manually specified radial velocity or redshift. So if a target and
observer are both specified, we can't also accept a radial velocity
or redshift.

## SpectralCoord.__new__#if:redshift is not None {lead}
We only deal with redshifts here and in the redshift property.
Otherwise internally we always deal with velocities.

## SpectralCoord.__new__#if:redshift is not None/if:not redshift.unit.is_equivalent(u.one) {lead}
For now, we can't specify redshift=u.one in quantity_input above
and have it work with plain floats, but if that is fixed, for
example as in https://github.com/astropy/astropy/pull/10232, we
can remove the check here and add redshift=u.one to the decorator

## SpectralCoord.__new__#if:observer is None {lead}
If we're initializing from an existing SpectralCoord, keep any
parameters that aren't being overridden

## SpectralCoord.__new__#if:observer is None or target is None {lead}
As mentioned above, we should only specify the radial velocity
manually if either or both the observer and target are not
specified.

## SpectralCoord._validate_coordinate {doc}

        Checks the type of the frame and whether a velocity differential and a
        distance has been defined on the frame object.

        If no distance is defined, the target is assumed to be "really far
        away", and the observer is assumed to be "in the solar system".

        Parameters
        ----------
        coord : `~astropy.coordinates.BaseCoordinateFrame`
            The new frame to be used for target or observer.
        label : str, optional
            The name of the object being validated (e.g. 'target' or 'observer'),
            which is then used in error messages.
        

## SpectralCoord._validate_coordinate#with:np.errstate(all="ignore") {lead}
If the distance is not well-defined, ensure that it works properly
for generating differentials
TODO: change this to not set the distance and yield a warning once
there's a good way to address this in astropy.coordinates
https://github.com/astropy/astropy/issues/10247

## SpectralCoord._validate_coordinate#if:"s" not in coord.data.differentials {lead}
If the observer frame does not contain information about the
velocity of the system, assume that the velocity is zero in the
system.

## SpectralCoord.replicate {doc}

        Return a replica of the `SpectralCoord`, optionally changing the
        values or attributes.

        Note that no conversion is carried out by this method - this keeps
        all the values and attributes the same, except for the ones explicitly
        passed to this method which are changed.

        If ``copy`` is set to `True` then a full copy of the internal arrays
        will be made.  By default the replica will use a reference to the
        original arrays when possible to save memory.

        Parameters
        ----------
        value : ndarray or `~astropy.units.Quantity` or `SpectralCoord`, optional
            Spectral values, which should be either wavelength, frequency,
            energy, wavenumber, or velocity values.
        unit : unit-like
            Unit for the given spectral values.
        observer : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`, optional
            The coordinate (position and velocity) of observer.
        target : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`, optional
            The coordinate (position and velocity) of target.
        radial_velocity : `~astropy.units.Quantity` ['speed'], optional
            The radial velocity of the target with respect to the observer.
        redshift : float, optional
            The relativistic redshift of the target with respect to the observer.
        doppler_rest : `~astropy.units.Quantity`, optional
            The rest value to use when expressing the spectral value as a velocity.
        doppler_convention : str, optional
            The Doppler convention to use when expressing the spectral value as a velocity.
        copy : bool, optional
            If `True`, and ``value`` is not specified, the values are copied to
            the new `SkyCoord` - otherwise a reference to the same values is used.

        Returns
        -------
        sc : `SpectralCoord` object
            Replica of this object
        

## SpectralCoord.replicate#if:copy {lead}
If value is being taken from self and copy is Tru

## SpectralCoord.replicate#if:(self.observer is None or self.target is None) and radial_velocity is None and redshift is None {lead}
Only include radial_velocity if it is not auto-computed from the
observer and target.

## SpectralCoord.quantity {doc}

        Convert the ``SpectralCoord`` to a `~astropy.units.Quantity`.
        Equivalent to ``self.view(u.Quantity)``.

        Returns
        -------
        `~astropy.units.Quantity`
            This object viewed as a `~astropy.units.Quantity`.

        

## SpectralCoord.observer~1 {doc}

        The coordinates of the observer.

        If set, and a target is set as well, this will override any explicit
        radial velocity passed in.

        Returns
        -------
        `~astropy.coordinates.BaseCoordinateFrame`
            The astropy coordinate frame representing the observation.
        

## SpectralCoord.observer~2#if:self._target is not None {lead}
Switch to auto-computing radial velocity

## SpectralCoord.target~1 {doc}

        The coordinates of the target being observed.

        If set, and an observer is set as well, this will override any explicit
        radial velocity passed in.

        Returns
        -------
        `~astropy.coordinates.BaseCoordinateFrame`
            The astropy coordinate frame representing the target.
        

## SpectralCoord.target~2#if:self._observer is not None {lead}
Switch to auto-computing radial velocity

## SpectralCoord.radial_velocity {doc}

        Radial velocity of target relative to the observer.

        Returns
        -------
        `~astropy.units.Quantity` ['speed']
            Radial velocity of target.

        Notes
        -----
        This is different from the ``.radial_velocity`` property of a
        coordinate frame in that this calculates the radial velocity with
        respect to the *observer*, not the origin of the frame.
        

## SpectralCoord.redshift {doc}

        Redshift of target relative to observer. Calculated from the radial
        velocity.

        Returns
        -------
        `astropy.units.Quantity`
            Redshift of target.
        

## SpectralCoord._calculate_radial_velocity {doc}

        Compute the line-of-sight velocity from the observer to the target.

        Parameters
        ----------
        observer : `~astropy.coordinates.BaseCoordinateFrame`
            The frame of the observer.
        target : `~astropy.coordinates.BaseCoordinateFrame`
            The frame of the target.
        as_scalar : bool
            If `True`, the magnitude of the velocity vector will be returned,
            otherwise the full vector will be returned.

        Returns
        -------
        `~astropy.units.Quantity` ['speed']
            The radial velocity of the target with respect to the observer.
        

## SpectralCoord._calculate_radial_velocity#assign:observer_icrs {lead}
Convert observer and target to ICRS to avoid finite differencing
calculations that lack numerical precision.

## SpectralCoord._normalized_position_vector {doc}

        Calculate the normalized position vector between two frames.

        Parameters
        ----------
        observer : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
            The observation frame or coordinate.
        target : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
            The target frame or coordinate.

        Returns
        -------
        pos_hat : `BaseRepresentation`
            Position representation.
        

## SpectralCoord._normalized_position_vector#assign:dp_norm[dp_norm == 0] {lead}
Reset any that are 0 to 1 to avoid nans from 0/0

## SpectralCoord.with_observer_stationary_relative_to {doc}

        A new  `SpectralCoord` with the velocity of the observer altered,
        but not the position.

        If a coordinate frame is specified, the observer velocities will be
        modified to be stationary in the specified frame. If a coordinate
        instance is specified, optionally with non-zero velocities, the
        observer velocities will be updated so that the observer is co-moving
        with the specified coordinates.

        Parameters
        ----------
        frame : str, `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
            The observation frame in which the observer will be stationary. This
            can be the name of a frame (e.g. 'icrs'), a frame class, frame instance
            with no data, or instance with data. This can optionally include
            velocities.
        velocity : `~astropy.units.Quantity` or `~astropy.coordinates.CartesianDifferential`, optional
            If ``frame`` does not contain velocities, these can be specified as
            a 3-element `~astropy.units.Quantity`. In the case where this is
            also not specified, the velocities default to zero.
        preserve_observer_frame : bool
            If `True`, the final observer frame class will be the same as the
            original one, and if `False` it will be the frame of the velocity
            reference class.

        Returns
        -------
        new_coord : `SpectralCoord`
            The new coordinate object representing the spectral data
            transformed based on the observer's new velocity frame.
        

## SpectralCoord.with_observer_stationary_relative_to#if:isinstance(frame, SkyCoord) {lead}
Start off by extracting frame if a SkyCoord was passed in

## SpectralCoord.with_observer_stationary_relative_to#if:isinstance(frame, BaseCoordinateFrame)/if:frame.data.differentials/if:velocity is not None {post}
otherwise frame is ready to go

## SpectralCoord.with_observer_stationary_relative_to#assign:init_obs_vel {lead}
Calculate the initial and final los velocity

## SpectralCoord.with_observer_stationary_relative_to#assign:new_data {lead}
Apply transformation to data

## SpectralCoord.with_radial_velocity_shift {doc}

        Apply a velocity shift to this spectral coordinate.

        The shift can be provided as a redshift (float value) or radial
        velocity (`~astropy.units.Quantity` with physical type of 'speed').

        Parameters
        ----------
        target_shift : float or `~astropy.units.Quantity` ['speed']
            Shift value to apply to current target.
        observer_shift : float or `~astropy.units.Quantity` ['speed']
            Shift value to apply to current observer.

        Returns
        -------
        `SpectralCoord`
            New spectral coordinate with the target/observer velocity changed
            to incorporate the shift. This is always a new object even if
            ``target_shift`` and ``observer_shift`` are both `None`.
        

## SpectralCoord.with_radial_velocity_shift#if:target_shift is None {lead}
The target or observer value is defined but is not a quantity object,
 assume it's a redshift float value and convert to velocity

## SpectralCoord.to_rest {doc}

        Transforms the spectral axis to the rest frame.
        
