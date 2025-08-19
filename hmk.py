import pygame
from time import *  

pygame.init()
screen = pygame.display.set_mode((800,800))

fish = pygame.image.load("fish.png")
fishimg = pygame.transform.scale(fish, (170,100)) 

oceanbg = pygame.image.load("oceanbg.jpeg")
oceanbgimg = pygame.transform.scale(oceanbg, (800,800)) 

fish_x = 100
fish_y = 10

keys = [False,False,False,False]
while fish_y < 700:
    screen.blit(oceanbgimg, (0,0))
    screen.blit(fishimg, (fish_x, fish_y))

    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                keys[0] = True

            if event.key == pygame.K_LEFT:
                keys[1] = True

            if event.key == pygame.K_DOWN:
                keys[2] = True
            
            if event.key == pygame.K_RIGHT:
                keys[3] = True

        if event.type == pygame.KEYUP: 
            if event.key == pygame.K_UP:
                keys[0] = False

            if event.key == pygame.K_LEFT:
                keys[1] = False

            if event.key == pygame.K_DOWN:
                keys[2] = False
            
            if event.key == pygame.K_RIGHT:
                keys[3] = False

    if keys[0]: 
        if fish_y > 0:
            fish_y -= 7
    
    if keys[1]: 
        if fish_x > 0:
            fish_x -= 7 
    
    if keys[2]: 
        if fish_y < 700:
            fish_y += 7
    
    if keys[3]:
        if fish_x < 700:
            fish_x += 7

    fish_y += 5
    sleep(0.05)
print("Game Over")

