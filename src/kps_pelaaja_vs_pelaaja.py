"""Rock-Paper-Scissors game with player vs player mode."""
from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):  # pylint: disable=too-few-public-methods
    """Rock-Paper-Scissors game where two human players play against each other."""

    def _toisen_siirto(self, ensimmaisen_siirto):
        """Get the second player's move from input."""
        return input("Toisen pelaajan siirto: ")
