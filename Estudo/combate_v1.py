# -*- coding: utf-8 -*-

class personagem:
    def __init__(self,nome, vida, ataque, defesa, especial):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.defesa = defesa
        self.vida_maxima = vida
        self.especial = especial

    def ataque_especial(self, alvo):
        if self.vida <= 0:
            print(f"{self.nome} está derrotado e não pode usar ataque especial.")
            return
        
        if self == alvo:
            print(f"{self.nome} Não pode atacar a sí mesmo.")
            return
        
        dano = self.ataque * 3

        print(f"{self.nome} Usou {self.especial} causando {dano} de dano!")

        alvo.receber_dano(dano)
    
    def exibir_status(self):
        if self.vida > 0:
            situacao = "Vivo"
        else:
            situacao = "Derrotado"

        print(f"Nome: {self.nome}")
        print(f"Vida: {self.vida}")
        print(f"Ataque: {self.ataque}")
        print(f"Defesa: {self.defesa}")
        print(f"Especial: {self.especial}")
        print(f"situação: {situacao}")


    def receber_dano(self, valor):
        self.vida -= valor
        if self.vida <0:
            self.vida = 0

    def curar(self, valor):
        self.vida += valor

        if valor <= 0:
            print("O valor da cura deve ser positivo")
            return
        
        if self.vida <= 0:
            print(f"{self.nome} está derrotado e não pode ser curado")
            return
        
        self.vida += valor

        if self.vida > self.vida_maxima:
            self.vida = self.vida_maxima

    def atacar(self, alvo):

        dano = self.ataque - alvo.defesa

        alvo.receber_dano(dano)
        if self.vida == 0:
            print(f"{self.nome} está derrotado e não pode atacar. ")
            return
        
        if self == alvo:
            print(f"{self.nome} não pode atacar a si mesmo.")
            return
        
        if dano < 1:
            dano =1

        alvo.receber_dano(dano)
            

guerreiro = personagem("Godfrey", 120, 25, 15, "Partir montanhas")
mago = personagem("Sand", 80, 35, 5, "Tempesade de fogo")
arqueiro = personagem("Lit", 100, 20, 10, "Liquidar alvo")
tanque = personagem("Trigon", 200, 5 ,50, "Juggernaut")




print("--- Inicío da batalha ---")


guerreiro.exibir_status()
print("-" * 20)

mago.exibir_status()
print("-" * 20)

arqueiro.exibir_status()
print("-" * 20)

guerreiro.ataque_especial(mago)
print("-" * 20)

mago.exibir_status()
print("-" * 20)