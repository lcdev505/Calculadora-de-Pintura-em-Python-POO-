class Calculadora:
    def __init__(self):
        self.__area_paredes = 0.0
        self.__area_teto = 0.0

    def calcular_area_paredes(self, comodo):
        self.__area_paredes = 2 * (comodo.largura + comodo.profundidade) * comodo.altura
        return self.__area_paredes
    
    def calcular_area_teto(self, comodo):
        self.__area_teto = comodo.largura * comodo.profundidade
        return self.__area_teto
    
    def calcular_litragem_tinta(self):
        if self.__area_paredes <= 0 or self.__area_teto <= 0:
            return 0.0
        return (self.__area_paredes + self.__area_teto) / 10