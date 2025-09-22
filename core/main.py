import urwid

from components.control.control import Control
from components.map.map import Map
from components.map.map_control import MapControl


palette = [
    ('black', 'black', 'black'),
    ('light gray', 'light gray', 'black'),
    ('dark red', 'dark red', 'black'),
    ('yellow', 'yellow', 'black'),
    ('light cyan', 'light cyan', 'black'),
    ('white', 'white', 'black'),
]

class Game:
    def __init__(self):
        self.score = 0.0

        self.screen = urwid.raw_display.Screen()

        self.map = Map(self.screen)
        self.map_control = MapControl(self.map, self)
        self.control = Control(self)

        self.map_widget = urwid.ListBox(urwid.SimpleListWalker([]))
        self.status_widget = urwid.Text(f"Score: {self.score}", align="left")

        self.frame = urwid.Frame(
            body=self.map_widget,
            footer=self.status_widget
        )

        self.loop = urwid.MainLoop(
            self.frame,
            palette=palette,
            unhandled_input=self.control.handle_input
        )

    def draw(self):
        self.map_widget.body = urwid.SimpleListWalker(self.map.render())

    def set_status(self, text: str):
        self.status_widget.set_text(text)

    def run(self):
        self.draw()
        self.loop.run()


if __name__ == "__main__":
    Game().run()
