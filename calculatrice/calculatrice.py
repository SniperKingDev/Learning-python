#on va créer une calculatrice simple en python avec les exceptions pour gérer les erreurs de division par zéro et les entrées invalides.
def calculer():
    try:
        # Demander à l'utilisateur de saisir deux nombres
        num1 = float(input("Entrez le premier nombre: "))
        num2 = float(input("Entrez le deuxième nombre: "))
        
        # Demander à l'utilisateur de choisir une opération
        operation = input("Choisissez une opération (+, -, *, /): ")
        
        # Effectuer l'opération choisie
        if operation == '+':
            resultat = num1 + num2
        elif operation == '-':
            resultat = num1 - num2
        elif operation == '*':
            resultat = num1 * num2
        elif operation == '/':
            if num2 == 0:
                raise ZeroDivisionError("Erreur: La Division par zéro est impossible.")
            resultat = num1 / num2
        else:
            raise ValueError("Erreur: Opération invalide.")
        
        print(f"Le résultat de {num1} {operation} {num2} est: {resultat}")
    
    except ValueError as ve:
        print(ve)
    except ZeroDivisionError as zde:
        print(zde)
    except Exception as e:
        print(f"Une erreur inattendue est survenue: {e}")
calculer()