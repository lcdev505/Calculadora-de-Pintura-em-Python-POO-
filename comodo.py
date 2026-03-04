class Comodo:
    def __init__(self, largura, profundidade, altura = 2.9):
        self.largura = largura
        self.profundidade = profundidade
        self.altura = altura

    @property
    def largura(self):
        return self.__largura
    
    @property
    def profundidade(self):
        return self.__profundidade
    
    @property
    def altura(self):
        return self.__altura
    
    @largura.setter
    def largura(self, valor):
        try:
            self.__largura = float(valor)
        except ValueError:
            raise ValueError(f"Largura inválida: {valor}")

    @profundidade.setter
    def profundidade(self, valor):
        try:
            self.__profundidade = float(valor)
        except ValueError:
            raise ValueError(f"Profundidade inválida : {valor}")

    @altura.setter
    def altura(self, valor):
        self.__altura = float(valor)