import pygame

class Balle(object):
    def __init__(self, position_x, position_y, rayon, couleur, vitesse_verticale):
        self.positionx = position_x
        self.positiony = position_y
        self.rayon = rayon
        self.couleur = couleur
        self.vitesse = vitesse_verticale

    def update(self):
        self.positiony += self.vitesse

    def draw_circle(self, surface):
        pygame.draw.circle(surface, self.couleur, [self.positionx, self.positiony], self.rayon)
