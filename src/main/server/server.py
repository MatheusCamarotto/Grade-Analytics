#Configurações básicas para o servidor flask

from flask import Flask

app = Flask(__name__)

app.register_blueprint()