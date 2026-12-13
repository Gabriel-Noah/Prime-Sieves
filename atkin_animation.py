from manim import *

class Atkin(Scene):
    def construct(self):
        # Algorithm data
        max = 100
        arr = [False] * (max + 1)

        # Creates the table
        self.t = []
        for i in range(max // 10):
            self.t.append(range(1 + i*10, 11 + i*10))
        self.it = IntegerTable(self.t, include_outer_lines=True)
        self.cells = []

        # Fits table to the frame
        self.it.width = config.frame_width - 1
        self.it.height = config.frame_height - 1

        # Animates the creation of the table
        self.play(Create(self.it))
        self.wait(.5)
        self.fill_cells(max)
        self.wait(1)

        # Algorithm
        arr[2] = True
        arr[3] = True
        self.flip_color(2)
        self.wait(0.25)
        self.flip_color(3)

        x = 1
        while x * x <= max:
            y = 1
            while y * y <= max:
                # Condition 1
                # n = 4x^2 + y^2
                n = (4 * x * x) + (y * y)
                if n <= max and (n % 12 == 1 or n % 12 == 5):
                    # Flips whether or not its prime
                    arr[n] = not arr[n]
                    self.flip_color(n)
                    self.wait(0.25)

                # Condition 2
                # n = 3x^2 + y^2
                n = (3 * x * x) + (y * y)
                if n <= max and n % 12 == 7:
                    arr[n] = not arr[n]
                    self.flip_color(n)
                    self.wait(0.25)

                # Condition 3
                # n = 3x^2 - y^2
                n = (3 * x * x) - (y * y)
                if x > y and n <= max and n % 12 == 11:
                    arr[n] = not arr[n]
                    self.flip_color(n)
                    self.wait(0.25)

                y += 1
            x += 1

        # Marks multiples of squares as non-prime
        i = 5
        while i * i <= max:
            if arr[i]:
                j = i * i
                while j <= max:
                    arr[j] = False
                    self.set_color(j, RED)
                    self.wait(0.25)
                    j += i * i

            i += 1

        self.wait(2)

    def fill_cells(self, max):
        self.cells = []
        for y in range(1, len(self.t) + 1):
            for x in range(1, len(self.t[0]) + 1):
                rect = self.it.get_highlighted_cell((y, x), color=RED, fill_opacity=1)
                self.it.add_to_back(rect)
                self.cells.append(rect)

    def flip_color(self, number):
        cell = self.cells[number-1]
        color = GREEN if cell.fill_color == RED else RED
        cell.set_fill(color, opacity=1)

    def set_color(self, number, color):
        cell = self.cells[number-1]
        cell.set_fill(color, opacity=1)
