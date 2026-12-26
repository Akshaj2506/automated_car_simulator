import pygame
import math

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
