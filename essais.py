# for et total
total = 0
for n in range(1,4):
    total+= n
    print("tour" ,n , "total", total)

# while
n = 1
while n <= 3 :
    print(n)
    n = n + 1
# break , continue
for n in range(1,11):
    if n == 4 :
        continue
    if n == 8 :
        break
    print(n)

# while true
while True:
    mot = input("Donner un mot : ")
    if mot == "stop":
        break
    print(mot)
print("Programme terminé")