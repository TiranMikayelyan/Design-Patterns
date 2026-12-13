class Subscriber:
    def notify(self):
        print("New video published!")


class Channel:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, user):
        self.subscribers.append(user)

    def new_video(self):
        for user in self.subscribers:
            user.notify()


channel = Channel()

user1 = Subscriber()
user2 = Subscriber()

channel.subscribe(user1)
channel.subscribe(user2)

channel.new_video()
