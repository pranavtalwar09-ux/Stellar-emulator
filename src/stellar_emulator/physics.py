import math

T_SUN = 5772.0 #Teff of Sun in Kelvin

def log_luminosity(radius: float, teff: float) -> float:
    """Return log10(L / L_sun) for a radius in solar radii and teff in kelvin."""
    return 2 * math.log10(radius) + 4 * math.log10(teff / T_SUN)
