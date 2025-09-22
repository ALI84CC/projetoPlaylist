import os

class SongRegisterView:
    def registry_song_initial(self) -> dict:
        self.__clear()
        print("Implementar Nova Música:  \n\n")

        title = input("Determine o nome da música:")
        artist = input("Determine o nome do artista: ")
        year = input("Determine o ano de publicação: ")

        new_song_informations ={
            "title" : title, "artist": artist,"year":year
        }

        return new_song_informations
    
  
    # representação de interação com o usuario
    def registry_song_success(self, controller_reponse: dict)-> None:
        self.__clear()
        message= '''
    Musica Cadastrada com Sucesso

    *Titulo : {}
    *Quantidade : {}
'''.format(
    controller_reponse["attributes"]["title"],
    controller_reponse["count"]
)
        print(message)

    def registry_song_fail(self, controller_response: dict) -> None:
         self.__clear()
         message= '''
            Falha ao Registrar a música 

        *Erro : {}

'''.format(
    controller_response["error"],
)
         
    def __clear(self):
        os.system('cls||clear')
     