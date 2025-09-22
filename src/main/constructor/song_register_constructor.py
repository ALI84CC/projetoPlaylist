from src.view .song_register_view import SongRegisterView
from src.controllers.song_register_controller import SongRegisterController
# songRegisterView -> Pascal Case (Classes)
# song_register_view -> Snake Case(Funções, metodos, variaveis)

def song_register_process():
    song_register_view = SongRegisterView()
    song_register_controller = SongRegisterController()

    new_song_informations = song_register_view.registry_song_initial()
    reponse = song_register_controller.insert(new_song_informations)
    # new_song_informations enviando para  controller

    if reponse["success"]:
        song_register_view.registry_song_success(reponse)
    else:
        song_register_view.registry_song_fail(reponse)