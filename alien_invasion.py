import sys
import pygame
from settings import Settings

class AlienInvasion:
    """Клас для управления ресурсами и поведением игры"""

    def __init__(self):
        
        """Инициализирует игру и создаёт ресурсы"""    
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_w,self.settings.screen_h))
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):
        
        """Запуск основного цикла игры"""
        while True:
            
            """Отслеживание событий клавиатуры и мыши"""
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    sys.exit()
            
            """Задаёт цвет фона окна"""
            self.screen.fill(self.settings.bg_color)
            """Отслеживание последнего прорисованного экрана"""    
            pygame.display.flip()


if __name__ == "__main__":
    
    """Создание экземпляра игры и запуск"""
    ai = AlienInvasion()
    ai.run_game()
