class Time:
    def __init__(self, nome: str, orcamento: float, posicao: int, jogadores: list, goalChance: float =0 ,points: int = 0, gols: int = 0,):
        self.__nome = nome;
        self.orcamento = orcamento;
        self.__posicao = posicao;
        self.jogadores = jogadores;
        self.__points = points;
        self.goalChance = goalChance
        self.gols = gols;
        chance = 0
        for p in self.jogadores:
            chance += p["overall"]
        self.goalChance = chance/10 - 30

    @property
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self, novoNome: str):
        if(novoNome != self.__nome):
            self.__nome = novoNome


    @property
    def posicao(self):
        return self.__posicao