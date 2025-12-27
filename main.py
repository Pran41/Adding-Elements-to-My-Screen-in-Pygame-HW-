import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My First Game Screen")

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    screen.fill((0, 0, 0))
    

    pygame.draw.rect(screen, (255, 0, 0), (270, 190, 100, 100))
    

    font = pygame.font.SysFont(None, 36)
    text = font.render("My Game", True, (255, 255, 255))
    screen.blit(text, (270, 300))
    
    pygame.display.flip()