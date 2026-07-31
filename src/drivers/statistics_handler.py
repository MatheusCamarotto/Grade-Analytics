# Arquivo para padronização das classes e funções do projeto.

import statistics
from .interfaces.driver_handler_interface import DriverHandlerInterface

class StatisticsHandler(DriverHandlerInterface):
    def __int__(self):
        self.__statistics = statistics

    #Função de média