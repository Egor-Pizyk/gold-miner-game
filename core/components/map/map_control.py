from .enums import CharacterDirection, Surface

MOVEMENT_KEYS = ['up', 'down', 'left', 'right']


class MapControl:
    def __init__(self, map, game):
        self.__map = map
        self.__game = game

    def handle_move(self, key: str):
        if key == "up":
            x, y = 0, -1
        elif key == "down":
            x, y = 0, 1
        elif key == "left":
            x, y = -1, 0
        elif key == "right":
            x, y = 1, 0
        else:
            return

        self.__map.character_direction = CharacterDirection[key]
        self.move(x, y)

    def hangle_mining(self):
        if self.__map.character_direction == CharacterDirection.up:
            x, y = 0, -1
        elif self.__map.character_direction == CharacterDirection.down:
            x, y = 0, 1
        elif self.__map.character_direction == CharacterDirection.left:
            x, y = -1, 0
        elif self.__map.character_direction == CharacterDirection.right:
            x, y = 1, 0
        else:
            return

        self.mine(x, y)

    def handle_action(self, key: str):
        if key in MOVEMENT_KEYS:
            self.handle_move(key)
        elif key == ' ':
            self.hangle_mining()

    def mine(self, dx: int, dy: int):
        new_x = self.__map.character_x + dx
        new_y = self.__map.character_y + dy
        point = self.__map.perlin_noise_map[new_y][new_x]
        if point != Surface.game_border.value['value']:
            self.__game.score += Surface.from_value(point).value['score']
            self.__map.perlin_noise_map[new_y][new_x] = Surface.air.value['value']
            self.__game.set_status(f'Score: {self.__game.score:.1f}')

    def move(self, dx: int, dy: int):
        new_x = self.__map.character_x + dx
        new_y = self.__map.character_y + dy
        if self.__map.perlin_noise_map[new_y][new_x] == Surface.air.value['value']:
            if 0 <= new_x <= self.__map.cols - 1:
                self.__map.character_x = new_x
            if 0 <= new_y <= self.__map.rows - 2:
                self.__map.character_y = new_y