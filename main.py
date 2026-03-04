from calculadora import Calculadora
from comodo import Comodo

calc = Calculadora()

try:
    comodo = Comodo(
        largura = input("Qual a largura do comodo? "),
        profundidade = input("Qual a profundidade do comodo? ")
    )

    print("A área das paredes é", calc.calcular_area_paredes(comodo))
    print("A área do teto é", calc.calcular_area_teto(comodo))
    print(f"A litragem necessária é {calc.calcular_litragem_tinta()}L")

except ValueError as e:
    print(f"Erro de entrada: {e}")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")