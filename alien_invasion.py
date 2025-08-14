import sys
import pygame
from settings import Settings
from ship import Ship


class AlienInvasion:
    """Клас для управления ресурсами и поведением игры"""

    def __init__(self):
        
        """Инициализирует игру и создаёт ресурсы"""    
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_w,self.settings.screen_h))
        pygame.display.set_caption("Alien Invasion")
        #self.ship = Ship(self.screen)
        self.ship = Ship(self)

    def run_game(self):
        
        """Запуск основного цикла игры"""
        while True:
            
            """Отслеживание событий клавиатуры и мыши"""
            self._check_events()
            """Отрисовка экрана"""
            self._update_screen()

    def _check_events(self):
        """Отслеживание событий клавиатуры и мыши"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _update_screen(self):
        """Задаёт цвет фона окна"""
        self.screen.fill(self.settings.bg_color)
        """Прорисовка корабля"""
        self.ship.blitme()
        """Отслеживание последнего прорисованного экрана"""    
        pygame.display.flip()

   
if __name__ == "__main__":
    
    """Создание экземпляра игры и запуск"""
    ai = AlienInvasion()
    ai.run_game()
