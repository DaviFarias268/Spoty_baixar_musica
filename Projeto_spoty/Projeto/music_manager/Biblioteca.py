import json
import os 
from musica import Musica

class Biblioteca:
    def __init__(self):
        self.musicas = [] #Começamos com uma lista vazia para as musicas

    #Criando um metodo de adicinar musicas na lista que esta vazia:
    def adicionar_musica(self,musicas):
        if not musicas: # Valida se a musica passada não é nula/vazia
            return f"A musica nao pode ser nula ou vazia"
        self.musicas.append(musicas)

    #Criando um metodo para listar as musicas
    def listar(self):
        if not self.musicas: # Se a lista de musicas for vazia
            print("Nenhuma musica na biblioteca")
            return
        for musica in self.musicas:
            print(musica)

    #Busca uma musica pelo seu titulo
    def buscar_musica(self,titulo):
        if not self.musicas: # Se a lista de musicas for vazia
            print("Nenhuma musica na biblioteca")
            return
        for musica in self.musicas:
            if musica.titulo == titulo:
                print(musica)
                return musica

        print(f"Musica {titulo} nao encontrada.")

    def salvar_biblioteca(self):
        dados = []

        if not self.musicas: # Se a lista de musicas for vazia
            print("Nenhuma musica na biblioteca")
            return
        for musica in self.musicas:
            dados.append(musica.to_dict())

        with open("biblioteca.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)

        print("Biblioteca salva com sucesso.")

    #Metodo para carregar a biblioteca
    def carregar(self):
        if not os.path.exists("biblioteca.json"):
            return
        with open("biblioteca.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        for dados in dados:
            musica = Musica.from_dict(dados)
            self.adicionar_musica(musica)
            print("Musica carregada com sucesso.")
            print(musica)
