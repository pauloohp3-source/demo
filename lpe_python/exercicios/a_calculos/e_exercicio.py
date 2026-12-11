#Importando as bibiliotecas necessárias.
from flask import request, jsonify, Blueprint

#Criando uma Blueprint (E auxilia na localização).
exercicio_5_bp = Blueprint("exercicio_5", __name__)

#Conteúdo desse exercício:
#CALCULAR ÁREA DO TRIÂNGULO. ============================================
@exercicio_5_bp.post("/consumo-combustivel")
def calculo_consumo_combustivel():

    # Pegar os valores no formato JSON.
    dados = request.get_json()

    distancia = dados.get("distancia")
    litros = dados.get("litros")

    resultado = distancia / litros

    return jsonify({"CONSUMO MÉDIO (KM/L) = ": resultado})