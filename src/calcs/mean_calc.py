#Calculo de média

from flask import request as FlaskRequest
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface

class MediaCalc:
    """ 
    Calculadora da média das notas
    """
    def __init__(self, driver_handler: DriverHandlerInterface):
        self.__driver_handler = driver_handler 

    def calculate(self, request: FlaskRequest) -> dict:
        body = request.json
        input_data = self.__validate_body(body=body)

        number_calculated = self.__process_data(grade=input_data)
        formated_response = self.__format_response(result=number_calculated)
        return formated_response


    def __validate_body(self, body: dict) -> float:
        if 'number' not in body:
            raise HttpUnprocessableEntityError("Body mal formatado")

        input_data = body["number"]
        return input_data

    def __process_data(self, grade: list[float]) -> float:
        mean = self.__driver_handler.mean(grade)
        return mean

    def __format_response(self, result: float) -> dict:
        return {
            'data': {
                'Calculator': 'Calculo de Média',
                'result': round(result, 2)
            }
        }