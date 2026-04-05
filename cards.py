import random
import pygame
import utilities as utils


class Card_types:

    SWORD = {
        "name": "Sword",
        "description": "A basic melee attack that deals moderate damage to a single enemy.",
        "effect": "Deals 10 damage to a single enemy.",
        "Other effects" : [],
        "damage": 10,
        "type": "attack",
        "target": "single",
        "image" : utils.load_image("weapons\\sword.png")
    }

    BOW = {
        "name": "Bow",
        "description": "A ranged attack that can hit enemies from a distance, but deals less damage than a sword.",
        "effect": "Deals 7 damage to a single enemy.",
        "Other effects" : [],
        "damage": 7,
        "type": "attack",
        "target": "single",
        "image":None
    }



class all_cards:
    def __init__(self):
        self.cards = {
            "Sword": Card_types.SWORD,
            "Bow": Card_types.BOW
        }
        self.current_cards = []
        
        #draw
        size = (200, 300)
        self.card_image = pygame.Surface(size)
    
    def get_random_card(self):
        """Clears current hand and picks 3 random cards."""
        self.current_cards = [random.choice(list(self.cards.values())) for _ in range(3)]

    # Removed @staticmethod so we can access self.current_cards correctly
    def draw_cards(self, screen: pygame.Surface, scale: dict):
        if not self.current_cards:
            return

        # Darken the background for focus
        overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        # Card base dimensions (scaled)
        base_w, base_h = 240, 380
        w = int(base_w * scale['overall'])
        h = int(base_h * scale['overall'])
        spacing = 40 * scale['overall']
        
        total_width = (len(self.current_cards) * w) + ((len(self.current_cards) - 1) * spacing)
        start_x = (screen.get_width() - total_width) // 2
        start_y = (screen.get_height() - h) // 2

        mouse_pos = pygame.mouse.get_pos()

        for i, card in enumerate(self.current_cards):
            cx = start_x + i * (w + spacing)
            cy = start_y
            card_rect = pygame.Rect(cx, cy, w, h)

            # 1. Main Card Container (Curved corners)
            pygame.draw.rect(screen, (35, 35, 40), card_rect, border_radius=15)
            pygame.draw.rect(screen, (180, 180, 190), card_rect, width=2, border_radius=15)

            # Draw highlight if hovering over card
            if card_rect.collidepoint(mouse_pos):
                pygame.draw.rect(screen, (255, 255, 255), card_rect, width=4, border_radius=15)

            # 2. Image Area (Top 3/5 of total height)
            img_h = int(h * 0.6)
            img_rect = pygame.Rect(cx + 10, cy + 10, w - 20, img_h - 40)
            
            if card.get('image') and isinstance(card['image'], pygame.Surface):
                scaled_card_image = pygame.transform.scale(card['image'], img_rect.size)
                screen.blit(scaled_card_image, img_rect.topleft)
            else:
                pygame.draw.rect(screen, (60, 60, 80), img_rect, border_radius=10) # Placeholder for image
            
            # 3. Name (Positioned at the transition between 3/5 and 2/5)
            name_y = cy + img_h - 10
            utils.draw_text(card['name'], (cx + w // 2, name_y), 
                            size=24 * scale['overall'], color="white", 
                            centered=True, surface=screen, bold=True)

            # 4. Text Area (Bottom 2/5 of total height)
            text_y = cy + img_h + 15
            
            # DMG and Target/Type
            stats_text = f"DMG: {card.get('damage', 0)} | {card.get('type', 'Skill').upper()}"
            utils.draw_text(stats_text, (cx + 15, text_y), 
                            size=16 * scale['overall'], color="#FFCC00", surface=screen)
            
            # Description
            desc = card.get('description', '')
            utils.draw_text(desc[:35], (cx + 15, text_y + 30), size=13 * scale['overall'], color="white", surface=screen)
            if len(desc) > 35:
                utils.draw_text(desc[35:70], (cx + 15, text_y + 48), size=13 * scale['overall'], color="white", surface=screen)

    def get_clicked_card(self, mouse_pos, screen_size, scale: dict):
        """Checks if a card was clicked, removes it from screen, and returns the selected card."""
        if not self.current_cards:
            return None

        base_w, base_h = 240, 380
        w = int(base_w * scale['overall'])
        h = int(base_h * scale['overall'])
        spacing = 40 * scale['overall']
        
        total_width = (len(self.current_cards) * w) + ((len(self.current_cards) - 1) * spacing)
        start_x = (screen_size[0] - total_width) // 2
        start_y = (screen_size[1] - h) // 2

        for i, card in enumerate(self.current_cards):
            cx = start_x + i * (w + spacing)
            cy = start_y
            card_rect = pygame.Rect(cx, cy, w, h)
            
            if card_rect.collidepoint(mouse_pos):
                chosen_card = self.current_cards[i]
                self.current_cards.clear()  # Clear selection so they disappear
                return chosen_card
        return None

class CARDS:
    # Modified so it defaults to "None" to easily initialize an empty player deck
    def __init__(self, name="None"):
        self.name = name
        self.data = []
        if name != "None":
            self.load_card(name)

    def upgrade(self, card):
        # Example upgrade logic: If the card is a sword, increase its damage by 5
        if card['name'] == "Sword":
            card['damage'] += 5
            card['description'] = f"Deals {card['damage']} damage to a single enemy."
        elif card['name'] == "Bow":
            card['damage'] += 3
            card['description'] = f"Deals {card['damage']} damage to a single enemy."
        # Add more upgrade logic for other card types as needed

    def add_card(self, name_or_dict):
        # Modified so we can pass either a string name or the dictionary straight from the click
        if isinstance(name_or_dict, dict):
            self.data.append(name_or_dict)
        else:
            self.load_card(name_or_dict)

    def load_card(self, name):
        if name == "Sword":
            self.data.append(Card_types.SWORD)
        elif name == "Bow":
            self.data.append(Card_types.BOW)