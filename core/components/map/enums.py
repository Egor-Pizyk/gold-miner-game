from enum import Enum


class Surface(Enum):
    air = {'graphic': ' ', 'value': -1, 'color': 'black', 'score': 0}
    stone = {'graphic': 'X', 'value': 0, 'color': 'light gray', 'score': 0.1}
    iron = {'graphic': 'I', 'value': 1, 'color': 'dark red', 'score': 0.5}
    gold = {'graphic': 'G', 'value': 2, 'color': 'yellow', 'score': 1}
    diamond = {'graphic': 'D', 'value': 3, 'color': 'light cyan', 'score': 3}

    game_border = {'graphic': '#', 'value': None, 'color': 'white', 'score': 0}

    @classmethod
    def from_value(cls, val):
        for surface in cls:
            if surface.value['value'] == val:
                return surface
        return None

class CharacterDirection(Enum):
    up = '↥'
    down = '↧'
    left = '↤'
    right = '↦'
