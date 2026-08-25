#Importando a classe Musica de outro arquivo
from musica import Musica
from Biblioteca import Biblioteca
import time

bi = Biblioteca()

lista_music = [
    Musica("The Show Must Go On","Queen","A Night at the Opera"),
    Musica("Bohemian Rhapsody","Queen","A Night at the Opera"),
    Musica("Don't Stop Me Now","Queen","A Night at the Opera")
]

for musica in lista_music:
    bi.adicionar_musica(musica)

bi.salvar_biblioteca()
time.sleep(0.5)

bi.carregar()