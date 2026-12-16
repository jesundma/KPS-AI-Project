"""Abstract base class for Rock-Paper-Scissors game variants."""
from abc import ABC, abstractmethod

from tuomari import Tuomari


class KiviPaperiSakset(ABC):  # pylint: disable=too-few-public-methods
    """Base class for Rock-Paper-Scissors game implementations."""

    def pelaa(self):
        """Run a game session."""
        tuomari = Tuomari()
        self._aloita_peli()

        while True:
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_siirto(ekan_siirto)

            if not (self._onko_ok_siirto(ekan_siirto)
                    and self._onko_ok_siirto(tokan_siirto)):
                break

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

        print("Kiitos!")
        print(tuomari)

    def _aloita_peli(self):
        """Initialize the game before starting play."""

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        """Get the second player's move based on the first player's move."""

    @staticmethod
    def _onko_ok_siirto(siirto):
        """Check if the given move is valid (k, p, or s)."""
        return siirto in ("k", "p", "s")
