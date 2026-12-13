class TV:
    def turn_on(self):
        print("TV is ON")


class Radio:
    def turn_on(self):
        print("Radio is ON")

class RemoteControl:
    def __init__(self, device):
        self.device = device

    def turn_on(self):
        self.device.turn_on()


tv_remote = RemoteControl(TV())
radio_remote = RemoteControl(Radio())

tv_remote.turn_on()
radio_remote.turn_on()
