import pygame

class Player(object):
    def __init__(self):
        self.rect = pygame.rect.Rect((450, 600, 150, 70))

    def handle_keys(self):
        key = pygame.key.get_pressed()
        dist = 2
        if key[pygame.K_LEFT]:
            self.rect.move_ip(-1, 0)
        if key[pygame.K_RIGHT]:
            self.rect.move_ip(1, 0)
        #if key[pygame.K_UP]:
        #    self.rect.move_ip(0, -1)
        #if key[pygame.K_DOWN]:
        #    self.rect.move_ip(0, 1)

    def draw(self, surface):
        pygame.draw.rect(surface, (0,0,128), self.rect)