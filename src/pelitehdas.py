"""Factory for creating Rock-Paper-Scissors game instances."""
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


def luo_peli(valinta):
    """Create a game instance based on the user's choice."""
    pelityypit = (
        ("a", KPSPelaajaVsPelaaja),
        ("b", KPSTekoaly),
        ("c", KPSParempiTekoaly),
    )
    for tunnus, pelityyppi in pelityypit:
        if valinta.endswith(tunnus):
            return pelityyppi()
    return None
