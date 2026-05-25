meals = ['breakfast', 'lunch', 'dinner']
foods = ['eggs', 'sandwich', 'steak']
for meal in meals:
    for food in foods:
        print(meal, food)
        

songs = ["Hello", "Yesterday", "Happy", "Hallelujah"]

for song in songs:
  print("Searching")
  if song == "Happy":
    print("Playing " + song)
    break
         

animals = ["cat", "giraffe", "lion", "leopard", "mouse"]
for animal in animals:
  if animal[0] == "l":
    continue
  print(animal)



products = ['ball', 'gloves']
colors = ['red', 'blue']
for i in products:
   for j in colors:
      print(j,i)