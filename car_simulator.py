# Example file showing a basic pygame "game loop"
import pygame
import math

SCREEN_HEIGHT = 720
SCREEN_WIDTH = 1280
VELOCITY = 200 # Initial Velocity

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
        self.angle = (self.angle + angle) % 360

        self.surface = pygame.transform.rotate(
            self.original_surface,
            self.angle
        )

    def move_forward(self, magnitude : float):
        self.pos_x += magnitude * math.cos(math.radians(self.angle))
        self.pos_y -= magnitude * math.sin(math.radians(self.angle))

    def move_backward(self, magnitude : float):
        self.pos_x -= magnitude * math.cos(math.radians(self.angle))
        self.pos_y += magnitude * math.sin(math.radians(self.angle))

    def brake(self):
        pass

def init_simulation():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    dt = 0
    vehicle = Vehicle(
        100, 40, "blue",
        screen.get_width() / 2,
        screen.get_height() / 2
    )

    while running:

        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            vehicle.move_forward(VELOCITY * dt)

        if keys[pygame.K_r]:
            vehicle.move_backward(VELOCITY * dt)

        moving_forward = keys[pygame.K_w]
        moving_backward = keys[pygame.K_r]

        if moving_forward or moving_backward:
            if keys[pygame.K_a]:
                vehicle.turn(60 * dt)

            if keys[pygame.K_d]:
                vehicle.turn(-60 * dt)

        vehicle_rect = vehicle.surface.get_rect(
            center=(vehicle.pos_x, vehicle.pos_y)
        )

        original_center = vehicle_rect.center
        vehicle_rect.clamp_ip(screen.get_rect())

        vehicle.pos_x += vehicle_rect.centerx - original_center[0]
        vehicle.pos_y += vehicle_rect.centery - original_center[1]

        screen.fill("black")

        screen.blit(
            vehicle.surface,
            vehicle_rect
        )

        pygame.display.flip()

    pygame.quit()

init_simulation()