#je vais créer un programme qui calcule la moyenne d'un éléve a parti de ces notes et qui affiche le résualtat final
# créer 
notes = tuple([12, 14, 16, 18, 20, 15, 17, 19, 13, 11, 20, 12, 15])

def calculer_moyenne(notes):
  somme = sum(notes)
  nombre_de_notes = len(notes)
  moyenne = somme / nombre_de_notes
  #envoyer la moyenne calculée à l'extérieur de la fonction
  return moyenne

moyenne_finale = calculer_moyenne(notes)
print("La moyenne de l'élève est:", round(moyenne_finale, 2))
#on veut savoir le type de notes et afficher les notes
print(type(notes))
print(notes)
