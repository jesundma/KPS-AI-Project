"""Rock-Paper-Scissors game with basic AI opponent."""
from kivi_paperi_sakset import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):  # pylint: disable=too-few-public-methods
    """Rock-Paper-Scissors game with a simple cyclic AI opponent."""

    def __init__(self):
        """Initialize the game state."""
        self._tekoaly = None
        self._ensimmainen_kierros = False

    def _aloita_peli(self):
        """Initialize the game by creating the AI player."""
        self._tekoaly = self._luo_tekoaly()
        self._ensimmainen_kierros = True

    def _luo_tekoaly(self):
        """Create and return an AI player."""
        return Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        """Get the AI player's move and optionally record the opponent's move."""
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")

        # Alkuperäinen peli tallentaa siirrot vasta ensimmäisen kierroksen jälkeen.
        if not self._ensimmainen_kierros:
            self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        self._ensimmainen_kierros = False

        return siirto
