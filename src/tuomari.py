"""Score tracker for Rock-Paper-Scissors games."""


class Tuomari:
    """Tracks scores, wins, and draws in a Rock-Paper-Scissors game."""

    def __init__(self):
        """Initialize score tracking."""
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        """Record a move and update the scores."""
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1

    def __str__(self):
        """Return a string representation of the current score."""
        return (f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\n"
                f"Tasapelit: {self.tasapelit}")

    def _tasapeli(self, eka, toka):
        """Check if the round is a draw."""
        return eka == toka

    def _eka_voittaa(self, eka, toka):
        """Check if the first player wins."""
        if eka == "k" and toka == "s":
            return True
        if eka == "s" and toka == "p":
            return True
        if eka == "p" and toka == "k":
            return True
        return False
