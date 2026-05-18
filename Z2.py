class Cherepashka:
    def __init__(self, x, y, s):
        self.x = x
        self.y = y
        self.s = s

    def go_up(self):
        self.y += self.s

    def go_down(self):
        self.y -= self.s

    def go_left(self):
        self.x -= self.s

    def go_right(self):
        self.x += self.s

    def evolve(self):
        self.s += 1

    def degrade(self):
        if self.s <= 1:
            raise ValueError("s не может стать меньше или равен 0")
        self.s -= 1

    def count_moves(self, x2, y2):
        moves_x = abs(x2 - self.x) // self.s
        moves_y = abs(y2 - self.y) // self.s
        return moves_x + moves_y

turtle = Cherepashka(0, 0, 2)

turtle.go_up()
turtle.go_right()

print("x =", turtle.x)
print("y =", turtle.y)
print("s =", turtle.s)

turtle.evolve()
print("После evolve s =", turtle.s)

turtle.degrade()
print("После degrade s =", turtle.s)

print("Ходов до точки 6, 4:", turtle.count_moves(6, 4))

try:
    turtle.degrade()
    turtle.degrade()
except ValueError as error:
    print(error)