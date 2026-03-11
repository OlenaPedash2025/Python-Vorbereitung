class GameSession:
    def __init__(self, sides: int):
        self.history = []
        self.sides = sides

    def add_result(self, result: int):
        self.history.append(result)

    @property
    def total_rolls(self) -> int:
        return len(self.history)

    @property
    def average_roll(self) -> float:
        if self.total_rolls == 0:
            return 0.0
        return sum(self.history) / self.total_rolls

    @property
    def statistics(self) -> dict:
        return {i: self.history.count(i) for i in range(1, self.sides)}