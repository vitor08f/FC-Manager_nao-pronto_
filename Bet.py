import random
from Time import Time
from Jogo import Jogo
class Bet:
    def __init__(self, jogo: Jogo, timeA: Time, bet: float = 0, ):
        self.jogo = jogo;
        self.timeA = timeA;
        self.bet = bet;

    def odd(self):
        odd1 = 10-self.jogo.time1.goalChance/10
        odd2 = 10-self.jogo.time2.goalChance/10
        print(f"odd {self.jogo.time1.nome} - {odd1}\nodd {self.jogo.time2.nome} - {odd2} ")
        odds = [odd1,odd2]
        return odds