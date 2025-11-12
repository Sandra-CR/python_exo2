# Importation
from app.utils import *

# Reset du terminal
clearTerminal()

# Titre et input pour "Press Start"
print('''\033[0;35m  
  ___ ___ ___ ___ ___   ___ _____ _   ___ _____ 
 | _ \\ _ \\ __/ __/ __| / __|_   _/_\\ | _ \\_   _|
 |  _/   / _|\\__ \\__ \\ \\__ \\ | |/ _ \\|   / | | 
 |_| |_|_\\___|___/___/ |___/ |_/_/ \\_\\_|_\\ |_|  
  \033[0m''')
input()

# Récupération du pseudo du joueur
joueur: str = pseudoJoueur()

# Propose au joueur de consulter les règles du jeu
rules(joueur)

# Courte introduction
introduction()

# Déroulement du jeu
jeu(joueur)