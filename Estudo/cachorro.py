class cachorro:
    nome = ""
    raca = ""
    disponibilidade = True


caramelo = cachorro()
caramelo.nome = "Cicar"
caramelo.raca = "Vira-lata"
caramelo.disponibilidade = "Disponivel"

print(dir(caramelo))
print(vars(caramelo))

print(caramelo.nome)
print(caramelo.raca)
print(caramelo.disponibilidade)