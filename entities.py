import pygame
import math
import pygame
import math

class Player:
    def __init__(self, start=None):
        if start is None:
            start = pygame.Vector2(1100 // 2, 700 // 2)

        self.position = pygame.Vector2(start)
        self.size = pygame.Vector2(80, 80)

        # Movement
        self.velocity = pygame.Vector2(0, 0)
        self.speed = 300          # pixels per second (IMPORTANT change)
        self.acceleration = 2000  # how fast you reach max speed
        self.friction = 8         # how quickly you slow down

        self.color = "blue"

        # Player image
        self.image = pygame.image.load("Assets/player.png").convert_alpha()
        self.image = pygame.transform.scale(
            self.image, (int(self.size.x), int(self.size.y))
        )
        self.rect = self.image.get_rect(center=self.position)

        self.screen = pygame.display.get_surface()

        # Rotation
        self.angle = 90
        self.target_angle = 90
        self.last_mouse_pos = pygame.mouse.get_pos()

    def move(self, dt):
        keys = pygame.key.get_pressed()

        # 1. Input direction
        move_dir = pygame.Vector2(
            (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT]),
            (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])
        )

        if move_dir.length_squared() > 0:
            move_dir = move_dir.normalize()

        # 2. Apply acceleration
        acceleration = move_dir * self.acceleration
        self.velocity += acceleration * dt

        # 3. Apply friction when no input
        if move_dir.length_squared() == 0:
            self.velocity *= (1 - min(self.friction * dt, 1))

        # 4. Clamp max speed
        if self.velocity.length_squared() > self.speed ** 2:
            self.velocity.scale_to_length(self.speed)

        # 5. Move player
        self.position += self.velocity * dt

        # 6. Clamp to screen (fixed bug: no elif)
        screen_w, screen_h = self.screen.get_size()

        img_half_w, img_half_h = self.size.x / 2, self.size.y / 2
        if self.position.x < img_half_w:
            self.position.x = img_half_w
            self.velocity.x = 0
        if self.position.y < img_half_h:
            self.position.y = img_half_h
            self.velocity.y = 0
        if self.position.x > screen_w - img_half_w:
            self.position.x = screen_w - img_half_w
            self.velocity.x = 0
        if self.position.y > screen_h - img_half_h:
            self.position.y = screen_h - img_half_h
            self.velocity.y = 0

        # 7. Rotation logic
        mouse_pos = pygame.mouse.get_pos()
        mouse_moved = mouse_pos != self.last_mouse_pos
        self.last_mouse_pos = mouse_pos

        if mouse_moved:
            dx = mouse_pos[0] - self.position.x
            dy = mouse_pos[1] - self.position.y
            self.target_angle = math.degrees(math.atan2(-dy, dx))
        elif move_dir.length_squared() > 0:
            self.target_angle = math.degrees(math.atan2(-move_dir.y, move_dir.x))

        # Smooth rotation (frame independent)
        angle_diff = (self.target_angle - self.angle + 180) % 360 - 180
        self.angle += angle_diff * min(15 * dt, 1)
        self.angle %= 360

        # Update rect
        self.rect.center = self.position

    def draw(self):
        rotated_image = pygame.transform.rotate(self.image, self.angle)
        rotated_rect = rotated_image.get_rect(center=self.position)
        self.screen.blit(rotated_image, rotated_rect.topleft)

    def get_rect(self):
        return self.rect

    def resize(self, scale: dict):
        size = self.size * scale['overall']
        self.image = pygame.transform.scale(
            self.image, (int(size.x), int(size.y))
        )
        self.rect = self.image.get_rect(center=self.position)
class Enemy:
    def __init__(self):
        pass
    
    def move(self):
        pass
    
    def draw(self):
        pass
    
    def get_rect(self):
        pass
    
    def resize(self, scale:dict):
        pass
# ==========================================
# Example Game Loop to test the functionality
# ==========================================
if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1100, 700))
    pygame.display.set_caption("Player Movement & Smooth Rotation Test")
    clock = pygame.time.Clock()

    player = Player()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Update
        player.move()

        # Render
        screen.fill((30, 30, 30)) # Dark grey background
        
        # We no longer need to pass 'screen' here since it gets it internally!
        player.draw()
        
        pygame.display.flip()
        clock.tick(60) # 60 FPS

    pygame.quit()