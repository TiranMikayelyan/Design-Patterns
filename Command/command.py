class TV:
    def turn_on(self):
        print("TV is ON")


class TurnOnCommand:
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        self.tv.turn_on()


tv = TV()
command = TurnOnCommand(tv)

command.execute()
