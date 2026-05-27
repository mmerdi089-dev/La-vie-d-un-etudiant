import sys
import time

def lancer_jeu():
    # =========================================================================
    # ÉTAPE 1 : INITIALISATION DES VARIABLES (LES JAUGES DE DÉPART)
    # =========================================================================
    energie = 100
    savoir_informatique = 0
    budget_fc = 60000  # Argent de départ à Kinshasa
    budget_usd = 0     # Le joueur n'a pas encore de dollars
    anglais = 0        # La jauge d'anglais commence à 0
    
    print("==================================================")
    print("       BIENVENUE DANS : LA VIE D'UN ÉTUDIANT       ")
    print("           - Simulateur de Stratégie -           ")
    print("==================================================")
    time.sleep(1)

    # =========================================================================
    # CHAPITRE 1 : KINSHASA (Monnaie : Franc Congolais)
    # =========================================================================
    print("\n--- CHAPITRE 1 : LES SACRIFICES DE KINSHASA ---")
    
    # --- SCÉNARIO 1 : Le Réveil à 05h30 ---
    print("\n[SCÉNARIO 1 : LE RÉVEIL À 05h30]")
    print("Le réveil sonne. Il fait encore nuit. Tu dois aller à l'ISTA.")
    print("A) Prendre un taxi express pour arriver en forme (Coûte 5 000 FC)")
    print("B) Attendre le bus bondé pour économiser (Gratuit, mais fatiguant)")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        budget_fc -= 5000
        energie -= 10
        print("\n-> Tu arrives vite et détendu, mais ton portefeuille s'allège.")
    else:
        energie -= 30
        print("\n-> Le bus était étouffant. Tu arrives fatigué mais tu as économisé.")

    # --- SCÉNARIO 2 : La coupure de courant ---
    print("\n[SCÉNARIO 2 : LA COUPURE DE COURANT]")
    print("C'est le soir, SNEL a coupé l'électricité. Tu dois réviser tes variables Python.")
    print("A) Allumer une bougie et coder la logique sur ton cahier (Méthode courage)")
    print("B) Aller dormir et abandonner la révision pour aujourd'hui")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        energie -= 15
        savoir_informatique += 20
        print("\n-> Tes yeux piquent, mais ton cerveau retient la logique du code ! +20% Savoir.")
    else:
        energie += 20
        savoir_informatique -= 5
        print("\n-> Tu as bien dormi, mais tu oublies tes cours. -5% Savoir.")

    # --- SCÉNARIO 3 : La distraction des potes ---
    print("\n[SCÉNARIO 3 : LA DISTRACTION DES POTES]")
    print("Tes amis t'appellent pour aller traîner au centre-ville alors que tu avais prévu de bosser.")
    print("A) Refuser poliment et rester concentré sur ton projet de jeu vidéo")
    print("B) Sortir avec eux pour décompresser un peu")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        savoir_informatique += 15
        print("\n-> Tu progresses sur ton projet ! Tes amis boudent, mais le code avance.")
    else:
        budget_fc -= 15000
        energie -= 20
        print("\n-> Tu as dépensé 15 000 FC pour les boissons et tu n'as pas codé.")

    # --- SCÉNARIO 3B : L'embrouille du campus (Zéro-Zéro et Dianko) ---
    print("\n[SCÉNARIO 3B : L'EMBROUILLE SUR LE CAMPUS]")
    print("Tu révises dans la cour. Des Diankos font du bruit et le 'Zéro-Zéro' vient te piquer ton stylo.")
    print("A) Rester de marbre, le regarder dans les yeux et imposer le respect")
    print("B) Fermer ton cahier, rigoler avec lui et faire le show pour t'intégrer")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        energie -= 10
        savoir_informatique += 15
        print("\n-> Impressionné, le Chef des Diankos calme le Zéro-Zéro. Tu révises en paix ! +15% Savoir.")
    else:
        budget_fc -= 15000
        energie -= 25
        savoir_informatique -= 10
        print("\n-> Tu passes l'après-midi à faire le Dianko. Temps et argent perdus. -10% Savoir.")

    # Vérification de sécurité avant les examens
    if energie <= 0 or budget_fc <= 0:
        game_over("Tu t'es effondré ou tu as manqué d'argent avant les examens à Kinshasa.")
        return

    # --- SCÉNARIO 4 : L'examen pratique à l'ISTA ---
    print("\n[SCÉNARIO 4 : L'EXAMEN PRATIQUE À L'ISTA]")
    print(f"C'est l'heure de l'examen. Ton niveau actuel en informatique est de : {savoir_informatique}%")
    if savoir_informatique >= 30:
        savoir_informatique += 15
        energie -= 20
        print("\n-> Grâce à tes révisions sur cahier, tu valides l'examen haut la main ! +15% Savoir.")
    else:
        energie -= 40
        savoir_informatique += 5
        print("\n-> Tu paniques devant l'ordinateur car tu as trop séché. Tu passes de justesse mais épuisé.")

    # --- SCÉNARIO 5 : Le test de langue pour le visa ---
    print("\n[SCÉNARIO 5 : LE TEST D'ANGLAIS POUR LE VISA]")
    print("Tu passes l'entretien à l'ambassade. L'agent te pose des questions en anglais.")
    print("A) Répondre en utilisant tes phrases techniques apprises par cœur")
    print("B) Hésiter et mélanger avec du français")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        anglais += 20
        print("\n-> L'agent est impressionné par ton sérieux. Visa accordé ! +20% Anglais.")
    else:
        budget_fc -= 10000  # Frais supplémentaires de dossier
        anglais += 5
        print("\n-> C'était stressant, ton père doit payer des frais pour débloquer le dossier.")

    # --- SCÉNARIO 6 : L'arrivée à l'aéroport ---
    print("\n[SCÉNARIO 6 : L'ARRIVÉE AUX ÉTATS-UNIS]")
    print("Tu atterris en Amérique ! Ton oncle t'accueille chaleureusement chez lui.")
    print("Ton oncle te donne une bourse de départ en Dollars pour lancer ta nouvelle vie.")
    budget_usd = 5000  # Tu passes aux dollars !
    energie = min(energie + 30, 100) # Tu te reposes chez l'oncle
    print(f"Nouveau Budget : {budget_usd} $ | Énergie rechargée.")

    # --- SCÉNARIO 6B : L'inscription académique (Le choix de l'université) ---
    print("\n[SCÉNARIO 6B : L'INSCRIPTION ACADÉMIQUE AUX USA]")
    print("Ton oncle ouvre son ordinateur. Tu dois choisir ton établissement pour ta Licence :")
    print("A) S'inscrire dans un 'Community College' (Économique : 2 000 $ | Moins de stress)")
    print("B) Viser la grande 'State University' (Prestigieux mais très cher : 4 500 $)")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        budget_usd -= 2000
        energie -= 10
        savoir_informatique += 10
        anglais += 10
        print("\n-> Choix malin. C'est économique, idéal pour t'adapter en douceur.")
    else:
        budget_usd -= 4500
        energie -= 25
        savoir_informatique += 20
        anglais += 15
        print("\n-> Le prestige coûte cher ! Le budget prend un coup et la pression monte.")

    # =========================================================================
    # CHAPITRE 2 : ÉTATS-UNIS (Monnaie : Dollar $)
    # =========================================================================
    print("\n--- CHAPITRE 2 : L'AVENTURE AMÉRICAINE ---")

    # --- SCÉNARIO 7 : Le premier jour de cours en Licence ---
    print("\n[SCÉNARIO 7 : LE PREMIER JOUR DE COURS EN COMPUTER SCIENCE]")
    print("Le prof américain parle super vite et projette des codes compliqués au tableau.")
    print("A) S'asseoir devant, lever la main et poser des questions malgré ton accent")
    print("B) Rester discret au fond de la classe pour ne pas te faire remarquer")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        energie -= 20
        savoir_informatique += 15
        anglais += 15
        print("\n-> Le prof repère ton potentiel et t'aide. +15% Savoir | +15% Anglais.")
    else:
        energie -= 35
        savoir_informatique += 5
        print("\n-> Tu passes inaperçu mais tu rentres frustré avec une nuit blanche de traduction en vue.")

    # --- SCÉNARIO 8 : Le grand projet de code en équipe ---
    print("\n[SCÉNARIO 8 : LE GRAND PROJET DE CODE EN ÉQUIPE]")
    print("Projet de 48h en équipe. Tes partenaires américains bloquent sur la logique de l'algorithme.")
    print("A) Prendre le clavier, imposer ta logique kinoise et mener l'équipe (Mode Leader)")
    print("B) Par timidité, les laisser gérer le code et t'occuper uniquement du design")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        energie -= 30
        savoir_informatique += 25
        anglais += 15
        print("\n-> Ton algorithme est parfait ! L'équipe décroche la note maximale. Respect ! +25% Savoir.")
    else:
        energie -= 15
        savoir_informatique += 5
        anglais += 5
        print("\n-> Ils font des bugs, le projet est rendu en retard. Tu n'as pas beaucoup appris.")

    # Vérification de sécurité finale
    if energie <= 0 or budget_usd <= 0:
        game_over("Tu as fait un burn-out ou tu es tombé à court de dollars en Amérique.")
        return

    # --- SCÉNARIO 9 : Le grand examen final de Licence ---
    print("\n[SCÉNARIO 9 : LE GRAND EXAMEN FINAL (LE JUGEMENT DU CODE)]")
    print("Dernière épreuve : Concevoir un algorithme mondial sécurisé sous pression.")
    print("A) Poser l'algorithme brut sur ton brouillon avant de coder (La méthode ISTA)")
    print("B) Coder directement les fonctions avancées sur l'ordinateur pour aller vite")
    
    choix = input("Votre choix (A ou B) : ").strip().upper()
    if choix == "A":
        energie -= 40
        savoir_informatique += 20
        print("\n-> Ta logique est en béton armé. Tu tapes un code propre et valide.")
    else:
        energie -= 50
        savoir_informatique += 5
        print("\n-> Une erreur de syntaxe invisible te bloque. Tu stresses face au chrono.")

    # =========================================================================
    # CALCUL ET AFFICHAGE DES ÉCRANS DE FIN
    # =========================================================================
    print("\n==================================================")
    print("           CALCUL DU RÉSULTAT FINAL...            ")
    print("==================================================")
    time.sleep(2)
    
    print(f"\n--- SCORE FINAL : Savoir informatique = {savoir_informatique}% | Énergie = {energie}% | Budget restant = {budget_usd}$ ---")

    if savoir_informatique >= 80 and energie > 10:
        print("\n🏆 [ÉCRAN : FIN LÉGENDE]")
        print("Félicitations ! Tu as validé ton transfert de Licence aux États-Unis avec mention !")
        print("Le professeur te propose un stage dans une grande entreprise de la Silicon Valley.")
        print("Ton jeu vidéo commence à générer ses premiers millions de dollars sur les stores.")
        print("Tu as prouvé que la logique kinoise associée au travail ne meurt jamais. Tu es un grand Développeur !")
    else:
        game_over("Ton niveau de savoir informatique était trop bas ou tu as fini totalement épuisé.")

def game_over(raison):
    print("\n❌ [ÉCRAN : GAME OVER]")
    print(f"Raison de l'échec : {raison}")
    print("Mais un bon développeur n'abandonne jamais !")
    print("1) RECOMMENCER LE JEU")
    print("2) QUITTER")
    
    choix_fin = input("Votre choix (1 ou 2) : ").strip()
    if choix_fin == "1":
        print("\nRéinitialisation de la machine... C'est reparti !\n")
        time.sleep(1)
        lancer_jeu()
    else:
        print("\nMerci d'avoir joué ! À bientôt.")
        sys.exit()

# Lancement du moteur du jeu au démarrage du script
if __name__ == "__main__":
    lancer_jeu()
