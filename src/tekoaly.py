"""Simple AI player with cyclic move pattern."""


class Tekoaly:
    """Basic AI that cycles through rock, paper, scissors."""

    def __init__(self):
        """Initialize the AI with a move counter."""
        self._siirto = 0

    def anna_siirto(self):
        """Return the next move in the cyclic pattern."""
        self._siirto = self._siirto + 1
        self._siirto = self._siirto % 3

        if self._siirto == 0:
            return "k"
        if self._siirto == 1:
            return "p"
        return "s"

    def aseta_siirto(self, siirto):
        """Record the opponent's move (unused in basic AI)."""
