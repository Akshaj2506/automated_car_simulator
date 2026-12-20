# Example file showing a basic pygame "game loop"
import pygame

SCREEN_HEIGHT = 1280
SCREEN_WIDTH = 720

class Vehicle():
    def __init__(self, width : int, height : int, color : str, pos_x : int, pos_y : int):
        self.WIDTH = width
        self.HEIGHT = height
        self.COLOR = color
        
        self.pos_x = pos_x
        self.pos_y = pos_y

        self.angle = 0

        self.original_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        self.original_surface.fill(color)

        self.surface = self.original_surface

    def turn(self, angle: float):
        self.angle += angle

        self.surface = pygame.transform.rotate(
            self.original_surface,
            self.angle
        )

def init_game():
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_HEIGHT, SCREEN_WIDTH))
    clock = pygame.time.Clock()
    running = True
    dt = 0
    vehicle = Vehicle(180, 90, "blue", (screen.get_width() / 2) - (180 / 2), screen.get_height() / 2 - (90 / 2))


    player_pos = pygame.Vector2(vehicle.pos_x, vehicle.pos_y)

    while running:

        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            player_pos.y -= 300 * dt

        if keys[pygame.K_s]:
            player_pos.y += 300 * dt

        if keys[pygame.K_a]:
            vehicle.turn(180 * dt)

        if keys[pygame.K_d]:
            vehicle.turn(-180 * dt)

        screen.fill("black")

        screen.blit(
            vehicle.surface,
            vehicle.surface.get_rect(center=player_pos)
        )

        pygame.display.flip()

    pygame.quit()

init_game()