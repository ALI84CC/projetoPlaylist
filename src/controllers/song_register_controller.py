from src.models.entities.music import Music
from src.models.repositories.musics_repository import music_repository

class SongRegisterController:
    def insert(self,new_song_informations: dict)-> dict:
        try:
            self.__verify_songs_infos(new_song_informations)
            self.__verify_if_song_already_registered(new_song_informations)
            self.__insert_song(new_song_informations)
            return self.__format_response(new_song_informations)
            # cria-se um tratamento de excessão para trazenew_song_informationsr para o usuario o que está acontecendo 
        except Exception as exception:
           return  self.__format_error_response(exception)
          
    def __verify_songs_infos(self,new_song_informations: dict) -> None:
        # criação de validações para as váriaves de inserção 
        if len(new_song_informations["title"]) > 100:
            raise Exception("Titulos com mais de 100 caracteres")
        year = int(new_song_informations['year'])
        if year>= 2026:
            raise Exception("Ano de música Inválido")
        
    def __verify_if_song_already_registered(self,new_song_informations: dict)-> None:
        # interaçao com a model
        new_song_title = new_song_informations['title']
        search_reponse = music_repository.find_music(new_song_title)
        if search_reponse is not None:
            raise Exception("Música já cadastrada")
        
    def __insert_song( self,new_song_informations: dict) -> None:
        new_music = Music(
            title = new_song_informations["title"],
            artist = new_song_informations["artist"],
            year = int( new_song_informations["year"])
        )

        music_repository.insert_music(new_music)
        # interaçao com a mode
    

    def __format_response(self,new_song_informations: dict) -> dict:
        return{
            "success":True,
            "count": 1,
            "attributes":{
              "title": new_song_informations["title"]  
            }
        }
    def __format_error_response(self, err: Exception) -> dict:
          return{
                "success": False,
                "error":str(err)
            }

