# Arquivo para padronização das classes e funções do projeto.

import statistics
from .interfaces.driver_handler_interface import DriverHandlerInterface

class StatisticsHandler(DriverHandlerInterface):
    def __init__(self):
        self.__statistics = statistics

    #Função de média
    def average(self, grade:list[float]) -> float:
        return self.__statistics.mean(grade)

    def median(self, grade:list[float]) -> float:
        return self.__statistics.median(grade)

    def mode(self, grade:list[float]) -> float:
        return self.__statistics.mode(grade)

    def variance(self, grade:list[float]) -> float:
        return self.__statistics.variance(grade)

    def standard_deviation(self, grade:list[float]) -> float:
        return self.__statistics.stdev(grade)

    def minimum(self, grade:list[float]) -> float:
        return self.__statistics.min(grade)

    def maximum(self, grade:list[float]) -> float:
        return self.__statistics.max(grade)