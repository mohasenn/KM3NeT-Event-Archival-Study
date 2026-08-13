import numpy as np

def Fractional_variability(flux, flux_err, debug=False):
    """
    Calculate the fractional variability (F_var) of a light curve.

    F_var measures the intrinsic variability of a source after removing
    the contribution from measurement uncertainties.

    Parameters
    ----------
    flux : array-like
        Measured flux values.

    flux_err : array-like
        Uncertainties corresponding to each flux measurement.
        Must have the same length as `flux`.

    debug : bool, optional
        If True, print the intermediate quantities used in the
        calculation. Default is False.

    Returns
    -------
    F_var : float
        Fractional variability of the flux. A value of 0.1 corresponds
        to approximately 10% fractional variability. Higher the value, 
        the source is strongly variable. Maximum value of F_var would be 1.0 

    Notes
    -----
    The calculation uses:

        F_var = sqrt[(S^2 - <sigma_err^2>) / <flux>^2]

    where S is the sample standard deviation (ddof=1) and
    <sigma_err^2> is the mean squared measurement uncertainty (i.e. error in flux).
    
    Reference: Vaughan, S., Edelson, R., Warwick, R. S., & Uttley, P. 2003, 
    Monthly Notices of the Royal Astronomical Society, 345, 1271    
    """

    flux = np.asarray(flux)
    flux_err = np.asarray(flux_err)

    if len(flux) != len(flux_err):
        raise ValueError("flux and flux_err must have the same length.")

    std2_flux = np.std(flux, ddof=1)**2
    mean2_flux = np.mean(flux)**2
    mse_flux = np.mean(flux_err**2)

    if std2_flux < mse_flux:
        print("WARNING: Flux variance is smaller than the mean squared error; F_var is not real.")
        return -1

    if debug:
        print("Standard deviation^2 :", std2_flux)
        print("Mean flux^2          :", mean2_flux)
        print("Mean error^2         :", mse_flux)

    return np.sqrt((std2_flux - mse_flux) / mean2_flux)


def Error_in_fractional_variability(flux, flux_err, debug=False):
    """
    Calculate the uncertainty on the fractional variability F_var.

    Parameters
    ----------
    flux : array-like
        Flux measurements.

    flux_err : array-like
        Corresponding 1-sigma flux uncertainties.

    debug : bool, optional
        Print intermediate quantities if True.

    Returns
    -------
    float
        Uncertainty ΔF_var. Returns -1 if F_var cannot be calculated.


    Notes
    -----

        Delta F_var = sqrt(F_var^2 + err(sigma_NXS^2)) - F_var

    where,

        err(sigma_NXS^2) =
            sqrt(term1^2 + term2^2)
    See the following references for term1 and term2
    
    Poutanen, J., Zdziarski, A. A., & Ibragimov, A. 2008,
    MNRAS, 389, 1427.
    """

    flux = np.asarray(flux, dtype=float)
    flux_err = np.asarray(flux_err, dtype=float)

    Fvar = Fractional_variability(flux, flux_err)

    if Fvar == -1:
        return -1

    N = len(flux)
    mean_flux = np.mean(flux)
    mean_err2 = np.mean(flux_err**2)

    term1 = np.sqrt(2 / N) * mean_err2 / mean_flux**2
    term2 = np.sqrt(mean_err2 / N) * (2 * Fvar / mean_flux)
    
    error_sigma2_NXS = np.sqrt(term1**2 + term2**2)
    error_Fvar = np.sqrt(Fvar**2 + error_sigma2_NXS)- Fvar

    if debug:
        print("N                       :", N)
        print("Mean flux               :", mean_flux)
        print("Mean error^2             :", mean_err2)
        print("F_var                    :", Fvar)
        print("Term 1                   :", term1)
        print("Term 2                   :", term2)
        print("err(sigma_NXS^2)         :", error_sigma2_NXS)
        print("Error in F_var           :", error_Fvar)

    return error_Fvar