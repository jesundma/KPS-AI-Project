"""Rock-Paper-Scissors game with an improved AI opponent."""
from kps_tekoaly import KPSTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSTekoaly):  # pylint: disable=too-few-public-methods
    """Rock-Paper-Scissors game with improved AI that remembers past moves."""

    def _luo_tekoaly(self):
        """Create and return an improved AI player."""
        return TekoalyParannettu(10)
