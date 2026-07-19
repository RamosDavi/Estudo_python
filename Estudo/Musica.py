class musica:
    nome = ""
    artista = "" 
    duracao = ""


AindaBem = musica()
AindaBem.nome = "Ainda Bem"
AindaBem.artista = "Marisa Monte"
AindaBem.duracao = "03:39"

Efemera = musica()
Efemera.nome = "Efêmera"
Efemera.artista = "Tulipa Ruiz"
Efemera.duracao = "3:45"

Felicidade = musica()
Felicidade.nome = "Felicidade"
Felicidade.artista = "Marcelo Jeneci & Laura Lavieri"
Felicidade.duracao = "4:13"

print(vars(AindaBem))
print(vars(Efemera))
print(vars(Felicidade))