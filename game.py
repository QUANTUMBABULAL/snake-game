# game.py

import pygame
import sys
import cv2
from settings import *
from snake import Snake
from apple import Apple
from hand_tracker import HandTracker

def opposite(dir):
    return {"UP": "DOWN", "DOWN": "UP", "LEFT": "RIGHT", "RIGHT": "LEFT"}[dir]

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Hand-Controlled Snake Game")
    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()
    tracker = HandTracker()

    while True:
        screen.fill(BLACK)

        # Quit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                tracker.release()
                pygame.quit()
                sys.exit()

        # Hand input
        gesture_direction, frame = tracker.get_direction()
        if gesture_direction and gesture_direction != opposite(snake.direction):
            snake.direction = gesture_direction

        if frame is not None:
            cv2.imshow("Hand Tracker", frame)
            cv2.waitKey(1)

        snake.move()

        # Apple eaten
        if snake.body[0] == apple.position():
            snake.grow()
            apple.reposition()

        # Collision
        x, y = snake.body[0]
        if snake.check_collision() or x < 0 or x >= SCREEN_WIDTH or y < 0 or y >= SCREEN_HEIGHT:
            print("Game Over!")
            tracker.release()
            pygame.quit()
            sys.exit()

        # Draw game
        snake.draw(screen)
        apple.draw(screen)

        pygame.display.update()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
