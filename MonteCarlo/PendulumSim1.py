import asyncio
import platform
import pygame
import math

# Pygame setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pendulum Simulation")
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Pendulum parameters
pivot = (WIDTH // 2, HEIGHT // 4)
length = 200  # Length of pendulum arm in pixels
mass = 1.0    # Mass of pendulum bob in kg
gravity = 9.81  # Acceleration due to gravity in m/s^2
damping = 0.995  # Damping factor (close to 1 for light damping)
theta = math.pi / 4  # Initial angle (radians)
theta_dot = 0.0  # Initial angular velocity
theta_ddot = 0.0  # Initial angular acceleration

def setup():
    global running
    running = True

def update_loop():
    global theta, theta_dot, theta_ddot, running
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Physics calculations
    # Angular acceleration: theta_ddot = -(g/L) * sin(theta) - damping * theta_dot
    theta_ddot = -(gravity / length) * math.sin(theta) - (1 - damping) * theta_dot
    
    # Update angular velocity and angle using Euler integration
    dt = 1.0 / FPS
    theta_dot += theta_ddot * dt
    theta += theta_dot * dt
    
    # Clear screen
    screen.fill(WHITE)
    
    # Draw pendulum
    # Convert angle to pixel coordinates
    bob_x = pivot[0] + length * math.sin(theta)
    bob_y = pivot[1] + length * math.cos(theta)
    
    # Draw arm
    pygame.draw.line(screen, BLACK, pivot, (bob_x, bob_y), 3)
    # Draw pivot
    pygame.draw.circle(screen, BLACK, pivot, 10)
    # Draw bob
    pygame.draw.circle(screen, RED, (int(bob_x), int(bob_y)), 20)
    
    pygame.display.flip()

async def main():
    setup()
    while running:
        update_loop()
        await asyncio.sleep(1.0 / FPS)

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())