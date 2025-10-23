import os
def limpatela():
    """
    Limpa a tela do console, compatível com Windows, Linux e macOS.
    """
    if os.name == 'nt':  # Para Windows
        os.system('cls')
    else:  # Para Linux e macOS
        os.system('clear')