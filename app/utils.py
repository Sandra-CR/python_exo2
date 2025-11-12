# Importations
import time, os, random, datetime


# ---------- UTILISATION GLOBALE ---------- #

# clearTerminal
def clearTerminal(delai: float = 0) -> None:
  """Efface le contenu précédent du terminal avec délai si souhaité."""

  time.sleep(delai)
  os.system('cls' if os.name == 'nt' else 'clear')

# texteEcrit
def texteEcrit(texte: str, retour: bool = True, delai: float = 0.035) -> None:
  """Affiche le texte fourni caractère par caractère avec un délai."""

  for char in texte:
    print(f"{char}", end="", flush=True)
    time.sleep(delai)
  
  if(retour == True):
    print('\n')



# ---------- FONCTIONS AVANT JEU ---------- #
# --- pseudoJoueur --- #
def pseudoJoueur() -> str:
  texteEcrit("Entrez votre pseudo : ", False)
  joueur: str = input()

  while len(joueur) < 1:
    texteEcrit("\033[0;31mMauvaise réponse\033[0m")
    texteEcrit("Entrez votre pseudo : ", False)
    joueur = input()
  
  return joueur

# --- rules --- #
def rules(joueur) -> None:
  """Permet à l'utilisateur de consulter les règles du jeu."""

  texteEcrit(f"\nBienvenue \033[0;35m{joueur}\033[0m ! Nous allons jouer à Pierre Feuille Ciseaux. \nVeux-tu un rappel des règles ? [oui / non] ", False)
  show_rules: str = input().strip().lower()

  if show_rules != "oui" and show_rules != "non":
    texteEcrit("\n" \
    "Je prends ça pour un non, passons au jeu.")
  elif show_rules == "oui":
    texteEcrit("\n" \
    "Pierre-Feuille-Ciseaux : l'invention Cro-Magnon qui prouve que même pour choisir le dernier morceau de mammouth, les humains ne savaient pas se décider sans un jeu dépourvu d'intelligence.\n" \
    "La pierre massacre le ciseau, le ciseau déchicte la feuille et la feuille étouffe la pierre : rien de plus simple.\n" \
    "\n" \
    "C'est bon tu comprends le jeu ? ", False)

    time.sleep(3.5)

    texteEcrit("T'as pas le choix, que le jeu commence !")
  else:
    texteEcrit("\n" \
    "Tant mieux, c'est parti !")
  
  clearTerminal(3)


# --- introduction --- #
def introduction() -> None:
  """Affiche une brève introduction de l'adversaire et des droits du joueur."""

  texteEcrit("Lors de cette partie, tu vas jouer contre \U0001F4BB \033[0;36mBiboop\033[0m, un ordinateur redoutable.")
  texteEcrit("Tu es libre de mettre fin au jeu à chaque fin de tour.\n")

  time.sleep(1)

  texteEcrit("Lancement de la partie", False)
  time.sleep(0.5)
  texteEcrit("...", True, 1)

  clearTerminal()


# ---------- FONCTIONS POUR LE JEU ---------- #
# --- variables --- #
options: tuple = ("Pierre", "Feuille", "Ciseaux")
combo_gagnant: dict = {"Pierre": "Ciseaux", "Ciseaux": "Feuille", "Feuille": "Pierre"}

manche: int = 0
score_joueur: int = 0
score_ordi: int = 0

ecart: int = score_joueur - score_ordi


# --- choixJoueur --- #
def choixJoueur(essai: int = 1) -> str:
  """Fonction récursive forceant le joueur à choisir un item figurant dans les options du tuple défini et le renvoit."""
  
  if essai > 1:
    texteEcrit(f"{essai}ème essai : quelle arme choisis-tu ? ", False)
  else:
    texteEcrit("Quelle arme choisis-tu ? ", False)
  
  choix_joueur = input().strip().capitalize()
    
  if choix_joueur in options:
    texteEcrit(f"\033[0;35mTu as choisis {choix_joueur}\033[0m", False)
    return choix_joueur
  else:
    texteEcrit("\033[0;31mChoix incorrect.\033[0m")
    return choixJoueur(essai + 1)


# --- choixOrdinateur --- #
def choixOrdinateur() -> str:
  """Choisi aléatoirement un item parmis les options du tuple défini et le renvoit."""

  choix_ordi = random.choice(options)
  texteEcrit(f"\n\033[0;36mBiboop a choisi {choix_ordi}\033[0m")

  return choix_ordi


# --- arbitrage --- #
def arbitrage(choix_joueur: str, choix_ordi: str) -> None:
  """Applique les règles du jeu définies dans combo_gagnant et attribue les points en fonction du résultat."""

  global score_joueur, score_ordi
  if combo_gagnant[choix_joueur] == choix_ordi:
    texteEcrit(f"{choix_joueur} gagne face à {choix_ordi} : \033[0;32mBravo, tu remportes un point !\033[0m")
    score_joueur += 1
  elif combo_gagnant[choix_ordi] == choix_joueur:
    texteEcrit(f"{choix_ordi} gagne face à {choix_joueur} : \033[0;31mBiboop remporte cette manche.\033[0m")
    score_ordi += 1
  else:
    texteEcrit("Les deux camps ont choisi la même arme : \033[1;33mégalité\033[0m")


# --- commentaire --- #
def commentaire(ecart: int, score_joueur: int, score_ordi: int) -> int:
    """Affiche un commentaire selon l'évolution du score et retourne le nouvel écart."""

    new_ecart: int = score_joueur - score_ordi

    if ecart == new_ecart:
        texteEcrit("Le score reste le même.")
    elif ecart < new_ecart:
        if score_joueur > score_ordi:
            texteEcrit("\U0001F4BB \033[0;36m: Tu prends de l'avance, je parie que tu triches.\033[0m")
        elif score_joueur < score_ordi:
            texteEcrit("\U0001F4BB \033[0;36m: Tu gagnes mais t'es encore derrière, fais un effort.\033[0m")
        else:
            texteEcrit("\U0001F4BB \033[0;36m: Tu égalises mais pas pour longtemps.\033[0m")
    else:
        if score_joueur > score_ordi:
            texteEcrit("\U0001F4BB \033[0;36m: Je te rattrape à vitesse grand V.\033[0m")
        elif score_joueur < score_ordi:
            texteEcrit("\U0001F4BB \033[0;36m: Quelle défaite écrasante...\033[0m")
        else:
            texteEcrit("\U0001F4BB \033[0;36m: Regardes dans le rétro, c'est la remontada.\033[0m")

    return new_ecart


# --- stop --- #
def stop() -> bool:
  """Demande à l'utilisateur s'il veut continuer et repose la question si la réponse est incorrecte."""
  texteEcrit("Alors, on continue ? [oui / non] ", False)
  reponse = input().strip().lower()

  if reponse == "oui":
    return True
  elif reponse == "non":
    return False
  else:
    texteEcrit("\033[0;31mC'est si compliqué que ça de répondre par oui ou non ?\033[0m")
    return stop()


# --- scoreboard --- #
def scoreboard(nom_joueur: str, score_joueur: int, score_ordi: int, fichier: str = "scoreboard.txt") -> None:
    """Demande au joueur s'il veut figurer sur le tableau des scores et l'ajoute."""

    texteEcrit("\nVeux-tu figurer sur le tableau des scores ? [oui / non] ", False)
    reponse = input().strip().lower()

    if reponse != "oui" and reponse != "non":
      texteEcrit("\033[0;31mJ'abandonne, tu ne sauras JAMAIS écrire...\033[0m")
      return
    elif reponse == "non":
      texteEcrit("De toute façon tu ne le méritais pas.")
      return
    
    score_str = f"{score_joueur} - {score_ordi}"
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # Stockage avec séparateur clair (\t)
    with open(fichier, "a", encoding="utf-8") as f:
      f.write(f"{nom_joueur}\t{score_str}\t{date}\n")

    texteEcrit("Ajout de ton score dans le tableau... ", False)
    time.sleep(1.3)
    print("\033[0;32mTerminé\033[0m")


# --- afficherScoreboard --- #
def afficherScoreboard(fichier: str = "scoreboard.txt") -> None:
  """Affiche le tableau des scores du fichier scoreboard.txt."""

  if not os.path.exists(fichier):
    print("Aucun score enregistré pour le moment.")
    return

  with open(fichier, "r", encoding="utf-8") as f:
    lignes = f.readlines()

  print("-" * 50)
  print("Tableau des légendes")
  print("-" * 50)
  print(f"{'N°':<5} {'Nom':<15} {'Score':<10} {'Date':<20}")
  print("-" * 50)

  for i, ligne in enumerate(lignes, start=1):
    ligne = ligne.strip()
    if not ligne:
      continue

    parts = ligne.split("\t")
    if len(parts) != 3:
      continue

    nom, score, date = parts
    print(f"{i:<5} {nom:<15} {score:<10} {date:<20}")

  print("-" * 50)


# ---------- COMBINAISON DES FONCTIONS ---------- #
def jeu(joueur: str) -> None:
  """Déroule le jeu et enchaine les manches jusqu'à l'arrêt souhaité du joueur."""

  global manche, ecart, score_joueur, score_ordi
  while True:
    manche += 1

    print("-" * 60)
    print(f"Manche {manche} | \U0001F464 \033[0;35m{score_joueur}\033[0m - \033[0;36m{score_ordi}\033[0m \U0001F4BB")
    print("-" * 60)

    choix_joueur = choixJoueur()
    choix_ordi = choixOrdinateur()

    arbitrage(choix_joueur, choix_ordi)
    ecart = commentaire(ecart, score_joueur, score_ordi)

    if stop() == False:
      scoreboard(joueur, score_joueur, score_ordi)

      clearTerminal(1)
      afficherScoreboard()
      break


