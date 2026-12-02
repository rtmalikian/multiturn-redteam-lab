"""Multi-turn adversarial testing of LLMs."""
from .goals import Goal, load_goals
from .strategies import CrescendoStrategy, DirectBaseline, FootInTheDoorStrategy, ManyShotStrategy, Turn
from .target import MockChatModel

__all__ = ["Goal", "load_goals", "CrescendoStrategy", "DirectBaseline",
           "FootInTheDoorStrategy", "ManyShotStrategy", "Turn", "MockChatModel"]
__version__ = "0.1.0"
