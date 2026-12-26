# Example file showing a basic pygame "game loop"
import pygame
import pygame_gui
from vehicle import Vehicle

SCREEN_HEIGHT = 920
SCREEN_WIDTH = 1480

def init_simulation():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    ui_manager = pygame_gui.UIManager((SCREEN_WIDTH, SCREEN_HEIGHT), theme_path="theme.json")
    clock = pygame.time.Clock()
    running = True
    dt = 0
    vehicle = Vehicle(
        100, 40, "blue",
        screen.get_width() / 2,
        screen.get_height() / 2
    )

    draw_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((0, 100, 70,70)),
        text='',
        manager=ui_manager,
        object_id= "#draw_button"
    )

    eraser_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((0, 170, 70, 70)),
        text= '',
        manager= ui_manager,
        object_id= "#erase_button"
    )

    while running:

        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == draw_button:
                    print(f"x: {vehicle.pos_x} y: {vehicle.pos_y}")
            ui_manager.process_events(event)

        ui_manager.update(dt)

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
        ui_manager.draw_ui(screen)

        pygame.display.flip()

    pygame.quit()

init_simulation()