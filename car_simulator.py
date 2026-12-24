# Example file showing a basic pygame "game loop"
import pygame
import math

SCREEN_HEIGHT = 920
SCREEN_WIDTH = 1480

class Vehicle():
    def __init__(self, width : int, height : int, color : str, pos_x : int, pos_y : int):
        self.WIDTH = width
        self.HEIGHT = height
        self.COLOR = color
        
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.velocity = 0 # default velocity

        self.MAX_VELOCITY = 800
        self.MIN_VELOCITY = -400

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

    def move_forward(self, dt:float):
        ACCELERATION = 200

        self.velocity = min(
            self.velocity + ACCELERATION * dt,
            self.MAX_VELOCITY
        )

    def apply_brake(self, dt : float):
        BRAKING_FORCE = 350

        if self.velocity > 0:
            self.velocity = max(
                self.velocity - BRAKING_FORCE * dt,
                0
            )
        elif self.velocity < 0:
            self.velocity = min(
                self.velocity + BRAKING_FORCE * dt,
                0
            )

    def update_position(self, dt : float):
        self.pos_x += self.velocity * dt * math.cos(math.radians(self.angle))
        self.pos_y -= self.velocity * dt * math.sin(math.radians(self.angle))

    def move_backward(self, dt : float):
        ACCELERATION = -200

        self.velocity = max(
            self.velocity + ACCELERATION * dt,
            self.MIN_VELOCITY
        )

    def apply_friction(self, dt: float):
        FRICTION = 50

        if self.velocity > 0:
            self.velocity = max(
                0,
                self.velocity - FRICTION * dt
            )

        elif self.velocity < 0:
            self.velocity = min(
                0,
                self.velocity + FRICTION * dt
            )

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
            vehicle.move_forward(dt)
        if keys[pygame.K_r]:
            vehicle.move_backward(dt)
        if keys[pygame.K_s]:
            vehicle.apply_brake(dt)
        if keys[pygame.K_a]:
            vehicle.turn(60 * dt)
        if keys[pygame.K_d]:
            vehicle.turn(-60 * dt)
        else:
            vehicle.apply_friction(dt)
        vehicle.update_position(dt)
        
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