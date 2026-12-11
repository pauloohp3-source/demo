#Importando as blibliotecas necessárias.
from flask import request, jsonify, Blueprint

#Criando uma Blueprint (E auxilia na localização).
exercicio_3_bp = Blueprint("exercicio_3", __name__)

#Conteúdo desse exercício:
#CALCULAR ÁREA DO CÍRCULO. ============================================
@exercicio_3_bp.post("/calculo-media")
def calculo_media():

    # Pegar os valores no formato JSON. 
    dados = request.get_json()

    nota_1 = dados.get("nota_1")
    nota_2 = dados.get("nota_2")
    nota_3 = dados.get("nota_3")

    resultado = (nota_1 + nota_2 + nota_3) / 3

    return jsonify({"MÉDIA = ": resultado})