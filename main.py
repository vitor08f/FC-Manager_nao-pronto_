from Time import *
from Jogo import *
from Bet import Bet

wplayer = [
    {"posicao ": "Goleiro", "nome": "José Sá", "camisa": 22, "perna": "D", "overall": 76},
    {"posicao ": "Meio Campo", "nome": "André", "camisa": 10, "perna": "D", "overall": 78},
    {"posicao ": "Meio Campo Direito", "nome": "João Gomes", "camisa": 10, "perna": "D", "overall": 78},
    {"posicao ": "Zagueiro Esquerdo", "nome": "Ladislav", "camisa": 10, "perna": "D", "overall": 78},
    {"posicao ": "Zagueiro", "nome": "Santiago Bueno", "camisa": 22, "perna": "D", "overall": 76},
    {"posicao ": "Ataque Direito", "nome": "Tolu Arokodare", "camisa": 22, "perna": "D", "overall": 76},
    {"posicao ": "Lateral Esquerdo", "nome": "Hugo Bueno", "camisa": 22, "perna": "D", "overall": 75},
    {"posicao ": "Lateral Direito", "nome": "Jackson Tchatchoua", "camisa": 22, "perna": "D", "overall": 74},
    {"posicao ": "Ataque Esquerdo", "nome": "Adam Armstrong", "camisa": 22, "perna": "D", "overall": 73},

]

bplayer = [
    {"posicao ": "Volante", "nome": "Joshua K.", "camisa": 20, "perna": "D", "overall": 89},
    {"posicao ": "Atacante", "nome": "Harry Kane", "camisa": 23, "perna": "D", "overall": 89},
    {"posicao ": "Meio Campo", "nome": "Jamal M.", "camisa": 37, "perna": "D", "overall": 88},
    {"posicao ": "Zagueiro", "nome": "Jonathan Tah", "camisa": 67, "perna": "D", "overall": 87},
    {"posicao ": "Meia Direito", "nome": "Olise", "camisa": 22, "perna": "D", "overall": 86},
    {"posicao ": "Meia Esquerdo", "nome": "Luiz Díaz", "camisa": 22, "perna": "D", "overall": 85},
    {"posicao ": "Zagueiro", "nome": "Dayot", "camisa": 22, "perna": "D", "overall": 85},
    {"posicao ": "Lateral Esquerdo", "nome": "Alphonso Davies", "camisa": 22, "perna": "D", "overall": 84},
    {"posicao ": "Goleiro", "nome": "Neuer", "camisa": 1, "perna": "D", "overall": 84},

]

perso = int(input("Criar time personalizado(0) ou usar time real(1)?:  "))

if perso == 0:
    nome = input("Nome do Time: ")
    saldo = 10**6
    palyers = wplayer
    posi = 20
    ptime = Time(nome,saldo,posi,palyers)

elif perso == 1:
    ptime = Time("Wolverhampton",100000, 12, wplayer)

bayer = Time("Bayer Muchen",100000, 2, bplayer)

jogo1 = Jogo(ptime,bayer,0)

jogo1.tempo1()
