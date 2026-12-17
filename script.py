for i in range(10):
  if i == 5:
    continue
  if i == 8:
    break
  print(i)
  print("This is iteration number:", i)
  
print("hello".upper())
print(("hello".capitalize()))
print("hello".find("l"))
crypto = ["Bitcoin", "Ethereum", "Litecoin"]
print(crypto[0])
crypto.insert(0, "Dogecoin")
print(crypto[0])
crypto.pop(0)
print(crypto)