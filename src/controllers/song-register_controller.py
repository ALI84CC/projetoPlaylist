class SongRegisterController:
    def insert(self,new_song_informations: dict)-> dict:
        try:
            self.__verify_songs_infos()
            self.__verify_if_song_already_registered()
            self.__insert_song()
            return self.__format_response()
            # cria-se um tratamento de excessão para trazer para o usuario o que está acontecendo 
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
        pass
    def __insert_song( self,new_song_informations: dict) -> None:
        # interaçao com a model
        pass
    def __format_response(self,new_song_informations: dict) -> dict:
        return{
            "succes":True,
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

