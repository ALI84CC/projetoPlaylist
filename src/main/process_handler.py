
from src.view .first_view import introduction_page

def start() -> None:
    while True:
        
        command = introduction_page()
        # command = input()
        if command == '1' : print("Inserindo música")
        elif command == '2':print("Criando Plalist")
        elif command == '5': exit()
        else: print("\n comando não encontrado, tente novamentez \n\n")