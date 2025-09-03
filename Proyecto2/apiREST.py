from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

class Conjunto100:
    def __init__(self, archivo='estado.json'):
        self.archivo = archivo
        if os.path.exists(self.archivo):
            with open(self.archivo, 'r') as f:
                self.numeros = json.load(f)
        else:
            self.numeros = list(range(1, 101))
            self.guardar()

    def guardar(self):
        with open(self.archivo, 'w') as f:
            json.dump(self.numeros, f)

    def extract(self, numero):
        if not isinstance(numero, int):
            raise ValueError("El numero debe ser un entero.")
        if numero < 1 or numero > 100:
            raise ValueError("El numero debe estar entre 1 y 100.")
        if numero not in self.numeros:
            raise ValueError(f"El numero {numero} ya fue extraido del conjunto.")
        self.numeros.remove(numero)
        self.guardar()

    def get_extraidos(self):
        return [n for n in range(1, 101) if n not in self.numeros]

    def get_faltantes(self):
        return self.numeros


conjunto = Conjunto100()

@app.route('/extraer', methods=['POST'])
def extraer():
    data = request.get_json()

    if not data or 'numero' not in data:
        return jsonify({"error": "Falta el campo 'numero' en el JSON"}), 400

    numero = data['numero']

    try:
        conjunto.extract(numero)
        # retornamos la lista de números extraídos
        extraidos = conjunto.get_extraidos()	
        return jsonify({
            "numeros_extraidos": extraidos,
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
        
@app.route('/reiniciar', methods=['POST'])
def reiniciar():
    if os.path.exists(conjunto.archivo):
        os.remove(conjunto.archivo)  # Borra el archivo con los números guardados
    conjunto.numeros = list(range(1, 101))  # Reinicia la lista del 1 al 100
    conjunto.guardar()  # Guarda el nuevo estado en archivo
    return jsonify({"mensaje": "Conjunto reiniciado correctamente."})


if __name__ == '__main__':
    app.run(debug=True)

