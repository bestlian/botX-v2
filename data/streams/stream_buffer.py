class StreamBuffer:
    def __init__(self):
        self.data = {}

    def update(self, pair, tick):
        if pair not in self.data:
            self.data[pair] = []
        self.data[pair].append(tick)
