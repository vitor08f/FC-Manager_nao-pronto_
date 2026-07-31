from Time import *
import random
import time 
from Bet import Bet
class Jogo:
    def __init__(self, time1: Time, time2: Time, tipo: int ):
        self.time1 = time1;
        self.time2 = time2;
        self.tipo = tipo; #0 é amistoso, #1 é jogo de liga, #2 é jogo de campeonat

    def criarAposta(self):
          bettime = input(f"{self.time1.nome} ou {self.time2.nome}")
          if bettime.lower() == self.time1.nome.lower():
                  bettime = self.time1
          elif bettime.lower() == self.time2.nome.lower():
                        bettime = self.time2
          else:
            print("Time inválido.")
            return None

          quant = float(input("Quanto Apostar"))
          if quant <= self.time1.orcamento and quant > 0:
                quant = quant;
          else: 
                quant = self.time1.orcamento

          bet1 = Bet(self,bettime,quant)
          return bet1
            

        

    def tempo1(self):
        atks1 = []
        for pl in self.time1.jogadores:
              if "Atacante" or "Meia" in pl["posicao "].split():
                    atks1.append(pl["nome"])
        atks2 = []
        for pl in self.time2.jogadores:
              if "Atacante" or "Meia" in pl["posicao "].split():
                    atks2.append(pl["nome"])        
        print(f"{self.time1.nome} VS {self.time2.nome}")
        print("Apostar na partida?")
        sn = input ("S ou N?")
        if sn.lower() == "s":
            self.criarAposta()
            print("Aposta feita!")
            
            
              
            

        temp = time.time()
        self.placar()
        time.sleep(10)  

        while time.time() - temp <= 300:
            print(self.time1.goalChance)
            chance1 = random.randint(0,99)
            print(chance1)
            if self.time1.goalChance >= chance1:
                self.time1.gols += 1
                print(f"GOL DO {self.time1.nome} !!!!\{round(time.time(),1)} - {random.choice(atks1)}")
            self.placar()
            time.sleep(20)
            
            print(self.time2.goalChance)
            chance2 = random.randint(0,99)
            print(chance2)
            if self.time2.goalChance >= chance2:
                self.time2.gols += 1
                print(f"GOL DO {self.time2.nome} !!!!\{time.time()} - {random.choice(atks1)}")

            self.placar()
            time.sleep(20)  
        self.time2.gols = 0
        self.time1.gols = 0
        if self.time1.gols > self.time2.gols:
                print(f"{self.time1.nome} Ganhou")
        elif(self.time1.gols == self.time2.gols) and ((self.tipo == 0) or (self.tipo == 1)):
                print("Empate")
        else:
                print(f"{self.time2.nome} Ganhou")

    def placar(self): 
            #tempo1(self.time1,self.time2)
            #temp = time.time()
            print(f"{self.time1.nome[:3]} : {self.time1.gols} X {self.time2.nome[:3]} : {self.time2.gols} ")
            #if (time.time() - temp >= 300):    
               
    def cronometro(self):
          cron = 0 
          for cron in range(45):
                cron += 1
                print(cron)
                time.sleep(0.11)