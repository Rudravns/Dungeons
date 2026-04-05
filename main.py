import pygame, os, sys
import utilities as utils
import entities
import cards

class game:
    def __init__(self, fps = 120):
        os.environ['SDL_VIDEO_CENTERED'] = '1'
        pygame.init()
        pygame.display.init()
        pygame.font.init()


        self.FULLSCREEN = utils.get_screen_size()
        self.FPS = fps
        self.dt = 0.004

        self.screen = pygame.display.set_mode(utils.BASE_SIZE, pygame.RESIZABLE)
        self.last_screen_size = utils.BASE_SIZE
        self.clock = pygame.time.Clock()

        #scaling method
        self.scale = {
            'width': 1,
            'height': 1,
            'overall': 1
        }   

        self.MASTER_DEBUG = True
        self.console_debug = False
        self.text_debug = True
        
        # FIXED: Was "cards", needs to be "Cards" to match your run loop logic
        self.state = "Cards"

        #objects
        self.player = entities.Player()
        self.player.resize(self.scale)
        
        #enemy
        self.enemies = []
        self.scale_window(*self.screen.get_size())

        #cards system (generates choices)
        self.cards = cards.all_cards()
        self.cards.get_random_card()

        # Added: Player's actual inventory/deck of acquired cards
        self.player_deck = cards.CARDS()

    
    def run(self):
        while True:
            self.dt = self.clock.tick(self.FPS) / 1000.0
            self.screen.fill("black")
            
            # Always draw the background and player so the game stays visible when paused
            self.screen.blit(utils.BG, (0, 0))
            self.player.draw()

            #draw UI
            self.draw_UI()
            
            if self.state == "Resumed":
                self.player.move(self.dt)
            elif self.state == "Paused":
                self.cards.draw_cards(self.screen, self.scale)
            elif self.state == "Cards":
                self.cards.draw_cards(self.screen, self.scale)     


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

                # NEW: Handle Card Clicks
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.state == "Cards":
                        chosen_card = self.cards.get_clicked_card(event.pos, self.screen.get_size(), self.scale)
                        if chosen_card:
                            # Add to the player deck & transition cleanly to the game!
                            self.player_deck.add_card(chosen_card)
                            self.state = "Resumed"

                if event.type == pygame.VIDEORESIZE:
                    if self.console_debug: print(f"Resized to {event.w, event.h}")
                    w, h = event.w, event.h
                    self.scale_window(w, h)
                    self.screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)


                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F12:
                        self.console_debug = not self.console_debug

                    if event.key == pygame.K_p:
                        self.state = "Paused" if self.state == "Resumed" else "Resumed"

                    if event.key == pygame.K_F11:
                        if self.screen.get_size() == self.FULLSCREEN:
                            w, h = self.last_screen_size
                            self.screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
                        else:
                            self.last_screen_size = self.screen.get_size()
                            w, h = self.FULLSCREEN
                            self.screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
                        
                        # Apply new settings
                        self.scale_window(w, h)
                        
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
            pygame.display.flip()
    
    def draw_UI(self):
        color = "black"
        font_size = self.scale['overall']*30
        if self.text_debug:
            utils.draw_text(f"FPS: {int(self.clock.get_fps())}", (10, 10), size=font_size, color=(color))
            utils.draw_text(f"Player Pos: {int(self.player.position.x)}, {int(self.player.position.y)}", (10, 50), size=font_size, color=(color))      


            # Optional: Print how many cards you've collected so far for testing!
            utils.draw_text(f"Deck: {len(self.player_deck.data)}", (10, 100), size=font_size*0.7, color="white")
    
    def scale_window(self, w, h): 
        self.scale['width'] = w / utils.BASE_SIZE[0]
        self.scale['height'] = h / utils.BASE_SIZE[1]
        self.scale['overall'] = min(self.scale['width'], self.scale['height'])  

        #scale objects
        self.player.resize(self.scale)
        utils.BG = pygame.transform.scale(utils.BG, (w, h))
        utils.BG.convert_alpha()
 
        if self.screen.get_size() != self.FULLSCREEN: 
            self.last_screen_size = (w, h)


if __name__ == "__main__":
    os.system("cls")
    app = game()
    app.run()
    pygame.quit()
    sys.exit()