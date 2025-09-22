import urwid

class Control:
    def __init__(self, game):
        self.game = game

    def handle_input(self, key):
        if key in ("q", "Q"):
            raise urwid.ExitMainLoop()
        else:
            self.game.map_control.handle_action(key)
            self.game.draw()
