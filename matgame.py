import pygame
import random
import time
import sys
import json
import os

class MathGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((900, 700))
        pygame.display.set_caption("Matematická hra")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 28)
        self.problem_font = pygame.font.Font(None, 56)  # Large font for falling problems

        self.score = 0
        self.speed = 800  # milliseconds
        self.last_move = time.time() * 1000
        self.game_over = False
        self.game_started = False

        # High scores file
        self.high_scores_file = "high_scores.json"
        self.high_scores = self.load_high_scores()

        # Game state
        self.state = "menu"  # menu, game, game_over
        self.difficulty = None
        self.selected_option = 0

        # Difficulty options
        self.difficulty_options = [
            {"name": "Sčítání do 20", "type": "add", "max": 20},
            {"name": "Sčítání do 99", "type": "add", "max": 99},
            {"name": "Odečítání do 20", "type": "sub", "max": 20},
            {"name": "Malá násobila - násobení", "type": "mul", "max": 10},
            {"name": "Malá násobila - dělení", "type": "div", "max": 10},
            {"name": "Velká násobila - násobení", "type": "mul", "max": 12},
            {"name": "Velká násobila - dělení", "type": "div", "max": 12},
            {"name": "Mix všech možností", "type": "mix", "max": 99},
        ]

        # Columns setup
        self.columns = [120, 240, 360, 480, 600, 720]
        self.col_state = {}
        for col in self.columns:
            self.col_state[col] = {
                'active_problem': None,
                'failed_problems': []
            }

        self.input_text = ""
        self.current_col_index = 0
        self.player_name = ""
        self.asking_for_name = False
        self.name_input = ""

    def load_high_scores(self):
        """Load high scores from file"""
        if os.path.exists(self.high_scores_file):
            try:
                with open(self.high_scores_file, 'r') as f:
                    data = json.load(f)
                    # Convert old format to new format if necessary
                    for key in data:
                        if isinstance(data[key], int):
                            data[key] = {'score': data[key], 'player': 'Anonymous'}
                    return data
            except:
                return {}
        return {}

    def save_high_scores(self):
        """Save high scores to file"""
        try:
            with open(self.high_scores_file, 'w') as f:
                json.dump(self.high_scores, f, indent=2)
        except:
            pass

    def generate_problem(self):
        """Generate problem based on difficulty"""
        if self.difficulty["type"] == "add":
            a = random.randint(1, self.difficulty["max"] // 2)
            b = random.randint(1, self.difficulty["max"] - a)
            problem_text = f"{a}+{b}"
            answer = a + b
        
        elif self.difficulty["type"] == "sub":
            a = random.randint(10, self.difficulty["max"])
            b = random.randint(1, a - 1)
            problem_text = f"{a}-{b}"
            answer = a - b
        
        elif self.difficulty["type"] == "mul":
            a = random.randint(1, self.difficulty["max"])
            b = random.randint(1, self.difficulty["max"])
            problem_text = f"{a}×{b}"
            answer = a * b
        
        elif self.difficulty["type"] == "div":
            b = random.randint(2, self.difficulty["max"])
            answer = random.randint(1, self.difficulty["max"])
            a = answer * b
            problem_text = f"{a}/{b}"
        
        elif self.difficulty["type"] == "mix":
            op_type = random.choice(["add", "sub", "mul", "div"])
            if op_type == "add":
                a = random.randint(1, 10)
                b = random.randint(1, 10)
                problem_text = f"{a}+{b}"
                answer = a + b
            elif op_type == "sub":
                a = random.randint(10, 20)
                b = random.randint(1, a - 1)
                problem_text = f"{a}-{b}"
                answer = a - b
            elif op_type == "mul":
                a = random.randint(1, 10)
                b = random.randint(1, 10)
                problem_text = f"{a}×{b}"
                answer = a * b
            else:
                b = random.randint(2, 10)
                answer = random.randint(1, 10)
                a = answer * b
                problem_text = f"{a}/{b}"
        
        return problem_text, answer

    def generate_next_problem(self):
        """Generate next problem in next available column"""
        attempts = 0
        while attempts < 6:
            col = self.columns[self.current_col_index]
            self.current_col_index = (self.current_col_index + 1) % 6
            
            if self.col_state[col]['active_problem'] is None:
                problem_text, answer = self.generate_problem()
                # Add equals sign to problem text
                display_text = f"{problem_text}="
                self.col_state[col]['active_problem'] = [0, display_text, answer]
                return
            
            attempts += 1

    def update_problems(self):
        now = time.time() * 1000
        if now - self.last_move > self.speed:
            for col in self.columns:
                if self.col_state[col]['active_problem'] is not None:
                    problem = self.col_state[col]['active_problem']
                    problem[0] += 20
                    
                    if problem[0] >= 600:  # reached bottom line
                        failed_text = problem[1]
                        self.col_state[col]['failed_problems'].append(failed_text)
                        
                        if len(self.col_state[col]['failed_problems']) > 3:
                            self.game_over = True
                        else:
                            self.col_state[col]['active_problem'] = None
                            self.generate_next_problem()
            
            self.last_move = now

    def check_answer(self):
        try:
            ans = int(self.input_text)
            
            for col in self.columns:
                if self.col_state[col]['active_problem'] is not None:
                    problem = self.col_state[col]['active_problem']
                    if problem[2] == ans:
                        self.score += 10
                        self.speed = max(200, self.speed - 20)
                        self.col_state[col]['active_problem'] = None
                        self.generate_next_problem()
                        break
        except ValueError:
            pass
        
        self.input_text = ""

    def draw_menu(self):
        """Draw difficulty selection menu"""
        self.screen.fill((0, 0, 0))
        
        title = self.font_large.render("Matematická hra - Výběr obtížnosti", True, (255, 255, 255))
        self.screen.blit(title, (50, 30))
        
        for i, option in enumerate(self.difficulty_options):
            if i == self.selected_option:
                color = (255, 255, 0)
                option_text = self.font.render(f"> {option['name']} <", True, color)
            else:
                color = (200, 200, 200)
                option_text = self.font.render(option['name'], True, color)
            
            self.screen.blit(option_text, (80, 100 + i * 50))
            
            # Display high score and player name for this difficulty
            difficulty_name = option['name']
            if difficulty_name in self.high_scores:
                hs_data = self.high_scores[difficulty_name]
                score = hs_data.get('score', 0)
                player = hs_data.get('player', 'N/A')
                hs_text = self.small_font.render(f"Best: {score} ({player})", True, (150, 255, 150))
                self.screen.blit(hs_text, (500, 105 + i * 50))
        
        instruction = self.small_font.render("Vyberte šipkami nahoru/dolů, Enter pro start", True, (150, 150, 150))
        self.screen.blit(instruction, (100, 650))
        
        pygame.display.flip()

    def draw_game(self):
        """Draw game screen"""
        self.screen.fill((0, 0, 0))
        
        # Draw top bar with game info
        difficulty_name = self.difficulty["name"]
        current_hs = self.high_scores.get(difficulty_name, {}).get('score', 0)
        top_bar = f"Matematická hra: {self.score} : Highscore: {current_hs}"
        top_bar_text = self.font.render(top_bar, True, (255, 255, 255))
        self.screen.blit(top_bar_text, (20, 10))
        
        # Draw columns
        for col in self.columns:
            state = self.col_state[col]
            
            # Draw bottom line (600)
            pygame.draw.line(self.screen, (100, 100, 100), (col - 50, 600), (col + 50, 600), 3)
            
            # Draw active problem with larger font
            if state['active_problem'] is not None:
                problem = state['active_problem']
                text = self.problem_font.render(problem[1], True, (255, 255, 255))
                self.screen.blit(text, (col - 50, problem[0]))
            
            # Draw failed problems below line
            for i, failed_problem in enumerate(state['failed_problems']):
                text = self.small_font.render(failed_problem, True, (200, 100, 100))
                y_pos = 620 + i * 25
                self.screen.blit(text, (col - 35, y_pos))

        # Draw input
        input_text = self.font.render(f"Odpověď: {self.input_text}", True, (255, 255, 255))
        self.screen.blit(input_text, (20, 660))

        pygame.display.flip()

    def draw_game_over(self):
        """Draw game over screen"""
        self.screen.fill((0, 0, 0))
        
        game_over_text = self.font_large.render(f"Hra skončila!", True, (255, 0, 0))
        self.screen.blit(game_over_text, (250, 150))
        
        score_text = self.font.render(f"Finální skóre: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (220, 250))
        
        # Show high score
        difficulty_name = self.difficulty["name"]
        current_hs_data = self.high_scores.get(difficulty_name, {})
        current_high = current_hs_data.get('score', 0)
        current_player = current_hs_data.get('player', 'N/A')
        
        if self.score > current_high:
            if self.asking_for_name:
                # Show input for player name
                name_prompt = self.font.render(f"Nové maximum! Zadejte jméno:", True, (255, 215, 0))
                self.screen.blit(name_prompt, (150, 350))
                
                name_input = self.font.render(f"> {self.name_input}_", True, (255, 215, 0))
                self.screen.blit(name_input, (200, 410))
                
                hint = self.small_font.render("Enter pro potvrzení", True, (150, 150, 150))
                self.screen.blit(hint, (300, 480))
            else:
                high_score_text = self.font.render(f"Nové maximum! 🎉 Nejlepší: {self.score}", True, (255, 215, 0))
                self.screen.blit(high_score_text, (100, 350))
        else:
            high_score_text = self.font.render(f"Nejlepší v kategorii: {current_high} ({current_player})", True, (200, 200, 200))
            self.screen.blit(high_score_text, (100, 350))
            
            restart_text = self.small_font.render("Stiskněte R pro novou hru, Q pro konec", True, (200, 200, 200))
            self.screen.blit(restart_text, (150, 480))
        
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if self.state == "menu":
                        if event.key == pygame.K_UP:
                            self.selected_option = (self.selected_option - 1) % len(self.difficulty_options)
                        elif event.key == pygame.K_DOWN:
                            self.selected_option = (self.selected_option + 1) % len(self.difficulty_options)
                        elif event.key == pygame.K_RETURN:
                            self.difficulty = self.difficulty_options[self.selected_option]
                            self.state = "game"
                            self.game_started = True
                            self.generate_next_problem()
                    
                    elif self.state == "game":
                        if event.key == pygame.K_RETURN:
                            self.check_answer()
                        elif event.key == pygame.K_BACKSPACE:
                            self.input_text = self.input_text[:-1]
                        else:
                            self.input_text += event.unicode
                    
                    elif self.state == "game_over":
                        if self.asking_for_name:
                            if event.key == pygame.K_RETURN:
                                # Save the high score with player name
                                difficulty_name = self.difficulty["name"]
                                self.high_scores[difficulty_name] = {
                                    'score': self.score,
                                    'player': self.name_input if self.name_input else "Anonymous"
                                }
                                self.save_high_scores()
                                self.asking_for_name = False
                            elif event.key == pygame.K_BACKSPACE:
                                self.name_input = self.name_input[:-1]
                            else:
                                if len(self.name_input) < 20:  # limit name length
                                    self.name_input += event.unicode
                        else:
                            if event.key == pygame.K_r:
                                self.__init__()
                            elif event.key == pygame.K_q:
                                running = False

            if self.state == "menu":
                self.draw_menu()
            
            elif self.state == "game":
                if self.game_over:
                    self.state = "game_over"
                    # Check if it's a new high score
                    difficulty_name = self.difficulty["name"]
                    current_high = self.high_scores.get(difficulty_name, {}).get('score', 0)
                    if self.score > current_high:
                        self.asking_for_name = True
                        self.name_input = ""
                else:
                    self.update_problems()
                    self.draw_game()
            
            elif self.state == "game_over":
                self.draw_game_over()

            self.clock.tick(60)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = MathGame()
    game.run()
