import sys

class ConjuntoNumeros:
    def __init__(self):
        # Inicializamos el conjunto con los números del 1 al 100
        self.numeros = set(range(1, 101))
    
    def extract(self, numero_extraido):
        # Validación de entrada: verificar que el número esté en el rango de 1 a 100
        if numero_extraido < 1 or numero_extraido > 100:
            raise ValueError("El número extraído debe ser un número natural entre 1 y 100.")
        
        # Verificamos si el número ya ha sido extraído previamente
        if numero_extraido not in self.numeros:
            raise ValueError("El número ya ha sido extraído previamente.")
        
        # Eliminamos el número extraído del conjunto
        self.numeros.remove(numero_extraido)
    
    def numero_faltante(self):
        # El número faltante es el que ya no está en el conjunto
        return (set(range(1, 101)) - self.numeros).pop()


def main():
    # Verificamos que se haya pasado un argumento
    if len(sys.argv) != 2:
        print("Uso: python app.py <numero_extraido>")
        sys.exit(1)
    
    try:
        # Obtenemos el número extraído del argumento de línea de comandos
        numero_extraido = int(sys.argv[1])

        # Creamos una instancia de la clase ConjuntoNumeros
        conjunto = ConjuntoNumeros()

        # Extraemos el número proporcionado por el usuario
        conjunto.extract(numero_extraido)

        # Calculamos el número faltante
        faltante = conjunto.numero_faltante()

        # Mostramos el resultado
        print(f"Se extrajo el número {numero_extraido}. El número faltante es: {faltante}")
    
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

