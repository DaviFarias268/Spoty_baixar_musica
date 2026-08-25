#Crindo uma classe chamado Musica:
class Musica:
    def __init__(self,titulo,artista,album):
        self.titulo = titulo
        self.artista = artista
        self.album = album

    def __str__(self):
        print("================MÚSICA================")
        return f"Título: {self.titulo}\nArtista: {self.artista}\nAlbum:({self.album})"

    def to_dict(self):
        return {"titulo": self.titulo, "artista": self.artista, "album": self.album} #Retorna um dicionario

    @classmethod
    def from_dict(cls, musica_dict): #Retorna um objeto da classe Musica
        return cls(musica_dict["titulo"], musica_dict["artista"], musica_dict["album"])
    