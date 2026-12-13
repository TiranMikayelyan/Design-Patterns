class Manager:
    def approve(self, days):
        if days <= 3:
            print("Manager approved")
        else:
            self.next.approve(days)


class Director:
    def approve(self, days):
        if days <= 10:
            print("Director approved")
        else:
            print("Request rejected")


manager = Manager()
director = Director()

manager.next = director

manager.approve(5)
