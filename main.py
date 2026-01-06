# Initialisation de la liste 
depenses = []
categories_autorisees = ["Transport", "Alimentation", "Loyer", "Fournitures", "Autre"]

while True:
    print("\n=== MENU COMPTABILITÉ ===")
    print("1. Ajouter une dépense")
    print("2. Afficher les dépenses")
    print("3. Afficher le total des dépenses")
    print("4. Analyse et détection d’anomalies")
    print("5. Quitter")

    choix = input("Choisissez une option : ")

    if choix == "1":
       
        while True:
            try:
                montant = float(input("Montant de la dépense : "))
                if montant > 0:
                    break
                else:
                    print("❌ Le montant doit être positif")
            except ValueError:
                print("❌ Veuillez saisir un nombre valide") # Gestion d'erreur 

        categorie = input("Catégorie : ")
        if categorie not in categories_autorisees:
            print("❌ Catégorie non autorisée")
        else:
            description = input("Description : ")
            depense = {
                "montant": montant,
                "categorie": categorie,
                "description": description
            }
            depenses.append(depense) # Ajout effectif à la liste
            print("✅ Dépense ajoutée avec succès")

    elif choix == "2":
        
        if not depenses:
            print("Aucune dépense enregistrée.")
        else:
            for i, d in enumerate(depenses):
                print(f"{i+1}. {d['categorie']} | {d['montant']} FCFA | {d['description']}")
    
    elif choix == "3":
        print("\n=== ANALYSE ET TOTAL ===")
        
        # 1. Initialisation de l'accumulateur 
        total = 0
        
        # 2. Boucle pour parcourir la liste des dépenses 
        for d in depenses:
            # On ajoute le montant de chaque dictionnaire au total
            total = total + d["montant"] 
        print(f"Le total cumulé de vos dépenses est : {total} FCFA")

    elif choix == "4":
        
        print("\n=== ANALYSE DES RISQUES ===")
        for d in depenses:
            if d["montant"] > 1000000:
                print(f"⚠️ Dépense élevée détectée : {d}")
            else:
                print("RAS, il n'y a pas de dépenses suspectes.")

    elif choix == "5":
        print("Fin du programme.")
        break 
    
    else:
        print("❌ Choix invalide")
