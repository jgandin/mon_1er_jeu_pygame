import os
import random
print("Repertoire courant:", os.getcwd())
import pygame
from classPlayer import Player
from classBalle import Balle


balles = [ Balle(random.randint(150, 550), 100, 10, [255,255,0], random.randint(2, 6)) for _ in range(10)]

pygame.init()
joueur = Player()

fenetre_principale = pygame.display.set_mode((700, 800))
bleu = [0, 0, 255]
fenetre_principale.fill(bleu)
pygame.display.set_caption("Attrape le rond")
bleu = [0, 0, 255]

my_clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    joueur.handle_keys() # mise a jour de letat du jeu
    for i in balles:
        i.update()
        if i.positiony > 800:
            i.positiony = 0
    fenetre_principale.fill(bleu)
    for i in balles:
        i.draw_circle(fenetre_principale)
    joueur.draw(fenetre_principale)
    my_clock.tick(40)
    pygame.display.flip()

pygame.quit()