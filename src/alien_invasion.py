import sys 
import pygame

from game import rungame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from fleet import Fleet

class AlienInvasion:
    """Gerencia o jogo e seus comportamentos."""

    def __init__(self):
        """Construtor da classe que inicializa o jogo e cria os recursos básicos"""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )

        pygame.display.set_caption("Alien Invasion")
        
        # Criando uma instância da classe Ship para representar a nave espacial
        self.ship = Ship(self.screen, self.settings)
         
        # Mudando a cor do plano de fundo em RGB
        self.bg_color = (self.settings.bg_color)
        
        self.bullets =(
             pygame.sprite.Group() 
        ) # Cria um grupo para armazenar os projéteis disparados pela nave

        self.aliens = (
            pygame.sprite.Group() 
        )# Cria um grupo para armazenar os alienígenas presentes no jogo
    
if __name__ == '__main__':
    alien_invasion = AlienInvasion()
    alien_invasion.run_game()
