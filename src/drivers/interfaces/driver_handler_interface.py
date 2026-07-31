#Contrato de implementações de drivers, definindo estrutura que eles devem seguir.

from abc import ABC, abstractmethod

class DriverHandlerInterface(ABC):

    #Contrato do metodo de media (.mean())
    @abstractmethod
    def average(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de mediana (.median())
    @abstractmethod
    def median(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de moda (.mode())
    @abstractmethod
    def mode(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de variancia (.variance())
    @abstractmethod
    def variance(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de desvio padrao (.stdev())
    @abstractmethod
    def standard_deviation(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de minimo (.min())
    @abstractmethod
    def minimum(self, grade: list[float]) -> float:
        pass

    #Contrato do metodo de maximo (.max())
    @abstractmethod
    def maximum(self, grade: list[float]) -> float:
        pass