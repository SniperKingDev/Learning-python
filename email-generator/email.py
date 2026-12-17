def Email(name):
  return f"{name}@gmail.com"
#l'utilisateur entre sin nom
name = input("Enter your name: ")
email_address = Email(name)
#ensuite on trouve son email et on l'affiche
print(f"Your email address is: {email_address}")
