class Pessoa:
    def __init__(self, nome, data_nascimento, genero):
        self.nome = nome
        self.curso = data_nascimento
        self.genero = genero


    def apresentar(self):
        print (f"Meu nome é {self.nome} e o meu gênero é {self.genero}")