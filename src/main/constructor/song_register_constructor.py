from src.view . song_register_view import SongRegisterView

# songRegisterView -> Pascal Case (Classes)
# song_register_view -> Snake Case(Funções, metodos, variaveis)

def song_register_process():
    song_register_view = SongRegisterView

    new_song_informations = song_register_view.registry_song_initial()
    # new_song_informations enviando para  controller