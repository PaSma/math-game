import curses
import random
import time

class MathGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.stdscr.clear()
        self.stdscr.nodelay(True)
        curses.curs_set(0)

        self.height, self.width = self.stdscr.getmaxyx()
        self.score = 0
        self.speed = 500  # milliseconds
        self.last_move = time.time() * 1000
        self.game_over = False

        self.problems = []  # [y, x, text, answer]
        self.input_text = ""

    def generate_problem(self):
        a, b = random.randint(1, 10), random.randint(1, 10)
        x = random.randint(5, self.width - 10)
        self.problems.append([1, x, f"{a}+{b}", a + b])

    def update_problems(self):
        now = time.time() * 1000
        if now - self.last_move > self.speed:
            for p in self.problems[:]:
                p[0] += 1  # move down
                if p[0] >= self.height - 2:  # near bottom
                    self.game_over = True
            self.last_move = now

    def check_answer(self):
        try:
            ans = int(self.input_text)
            for p in self.problems[:]:
                if p[3] == ans:
                    self.problems.remove(p)
                    self.score += 10
                    self.speed = max(100, self.speed - 20)  # speed up
                    break
        except ValueError:
            pass
        self.input_text = ""

    def draw(self):
        self.stdscr.clear()

        # Draw problems
        for p in self.problems:
            if 0 <= p[0] < self.height and 0 <= p[1] < self.width:
                try:
                    self.stdscr.addstr(p[0], p[1], p[2])
                except curses.error:
                    pass  # ignore if out of bounds

        # Draw score
        score_text = f"Score: {self.score}"
        self.stdscr.addstr(0, 0, score_text)

        # Draw input
        input_display = f"Your answer: {self.input_text}"
        self.stdscr.addstr(self.height - 1, 0, input_display)

        if self.game_over:
            game_over_text = f"Game Over! Final Score: {self.score} (Press R to restart, Q to quit)"
            self.stdscr.addstr(self.height // 2, (self.width - len(game_over_text)) // 2, game_over_text)

        self.stdscr.refresh()

    def run(self):
        while True:
            # Handle input
            try:
                key = self.stdscr.getch()
                if key != -1:
                    if self.game_over:
                        if key == ord('r') or key == ord('R'):
                            # Restart game
                            return True  # signal to restart
                        elif key == ord('q') or key == ord('Q'):
                            return False  # signal to quit
                    else:
                        if key == 10:  # Enter
                            self.check_answer()
                        elif key == 127 or key == 8:  # Backspace
                            self.input_text = self.input_text[:-1]
                        elif 32 <= key <= 126:  # printable characters
                            self.input_text += chr(key)
            except curses.error:
                pass

            if not self.game_over:
                self.update_problems()

                # Generate new problem occasionally
                if random.random() < 0.05 and len(self.problems) < 5:
                    self.generate_problem()

            self.draw()
            time.sleep(0.1)

def main(stdscr):
    while True:
        game = MathGame(stdscr)
        if not game.run():
            break

if __name__ == "__main__":
    curses.wrapper(main)