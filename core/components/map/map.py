import random
from math import floor

import urwid
from perlin_noise import PerlinNoise

from .enums import Surface, CharacterDirection


class Map:
    def __init__(self, screen):
        cols, rows = screen.get_cols_rows()

        self.rows = rows - 1
        self.cols = cols
        self.character_x = cols // 2
        self.character_y = rows // 2

        self.perlin_noise_map = self.generate_map()
        self.character_direction = CharacterDirection.right

    def  generate_map(self):
        terrain_width = max(self.cols, self.rows)
        structure_map = self.generate_structure_map(terrain_width)
        return self.generate_resource_map(terrain_width, structure_map)

    @staticmethod
    def generate_structure_map(terrain_width: int):
        structure_noise = PerlinNoise(octaves=2, seed=random.randint(1, 10 * 1000))
        amp = 1
        period = 24

        landscale = [[0 for _ in range(terrain_width)] for _ in range(terrain_width)]

        for position in range(terrain_width ** 2):
            x = floor(position / terrain_width)
            y = floor(position % terrain_width)
            noise = floor(structure_noise([x / period, y / period]) * amp)
            landscale[int(y)][int(x)] = int(noise)

        return landscale

    @staticmethod
    def generate_resource_map(terrain_width: int, structure_map: list[list[int]]):
        ore_noise = PerlinNoise(octaves=3)
        for x in range(terrain_width):
            for y in range(terrain_width):
                if structure_map[y][x] == Surface.stone.value['value']:
                    n_iron = (ore_noise([x / 20, y / 20]) + 1.1) / 2
                    ore_noise.seed = random.randint(1, 10 ** 5)
                    n_gold = (ore_noise([x / 20, y / 20]) + 1.2) / 2
                    ore_noise.seed = random.randint(1, 10 ** 5)
                    n_diamond = (ore_noise([x / 20, y / 20]) + 1.3) / 2

                    if n_diamond > 0.9:
                        structure_map[y][x] = Surface.diamond.value['value']
                    elif n_gold > 0.75:
                        structure_map[y][x] = Surface.gold.value['value']
                    elif n_iron > 0.65:
                        structure_map[y][x] = Surface.iron.value['value']

        return structure_map


    def render(self):
        rendered_map = []
        for y in range(self.rows):
            row_markup = []
            for x in range(self.cols):
                if y == self.character_y and x == self.character_x:
                    row_markup.append(('white', self.character_direction.value))
                elif x in [0, self.cols - 1] or y in [0, self.rows - 1]:
                    row_markup.append((
                        Surface.game_border.value['color'],
                        Surface.game_border.value['graphic']
                    ))

                else:
                    cell = self.perlin_noise_map[y][x]
                    surface = Surface.from_value(cell)
                    row_markup.append((surface.value['color'], surface.value['graphic']))
            rendered_map.append(urwid.Text(row_markup))
        return rendered_map
