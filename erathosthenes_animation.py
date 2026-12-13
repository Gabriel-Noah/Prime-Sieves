from manim import *

class Erathosthenes(Scene):
    def construct(self):
        # Algorithm data
        max = 101
        p = set(range(2, max))

        # Creates the table
        t = []
        for i in range(max // 10):
            t.append(range(1 + i*10, 11 + i*10))
        self.it = IntegerTable(t, include_outer_lines=True)

        # Removes the 1 entry
        self.it.get_entries((1, 1,)).color = BLACK

        # Fits table to the frame
        self.it.width = config.frame_width - 1
        self.it.height = config.frame_height - 1

        # Animates the creation of the table
        self.play(Create(self.it))
        self.wait(1)

        for i in range(2, max):
            # Sets are a magical data structure where doing this is pretty much free
            if not i in p:
                continue

            # This number is prime!
            self.highlight_num(i, GREEN)
            self.wait(0.25)

            # Optimization because for any j < i i * j has already been removed
            j = i
            while i * j < max:
                # This number is composite
                self.highlight_num(i * j, RED)

                # Removes i * j from the set, does nothing if already removed
                p.discard(i * j)
                j += 1
                self.wait(0.25)

    def highlight_num(self, number, color):
        if number % 10 == 0:
            x = 10
            y = number // 10
        else:
            y = (number // 10) + 1
            x = number % 10

        self.it.add_highlighted_cell((y, x), color)
