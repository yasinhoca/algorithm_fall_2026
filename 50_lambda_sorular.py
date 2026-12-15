import random

liste = [random.randint(0,100) for i in range(100)]

# for i in range(100):
#     liste.append(random.randint(0,100))

print(liste)

#1 50'den küçükler ve büyükleri ayıralım

liste50denkucuk = list(filter(lambda x:x<50,liste))
print("\n\n50'den küçükler:")
print(liste50denkucuk)

liste50denbuyuk = list(filter(lambda x:x>=50,liste))
print("\n\n50'den büyükler:")
print(liste50denbuyuk)

#2 50'den küçük ve çift olanları
liste50denkucukvecift = list(filter(lambda x:x<50 and x%2==0,liste))
print("\n\n50'den küçük ve çift olanlar:")
print(liste50denkucukvecift)
print(len(liste50denkucukvecift)," adet sayı var")

#90'dan küçük olanlara 90'a eşitle

min90 = list(map(lambda x:x if x>=90 else x+(90-x),liste))
print(min90)

#25 ve 50 arasını 0 yap
range25_50 = list(map(lambda x:0 if x>25 and x<50 else x,liste))
print(range25_50)

from functools import reduce
r = reduce(lambda x,y:x+y,liste)
print("Toplam",r)

min = reduce(lambda x,y:x if x<y else y,liste)
print("Min = ",min)

max = reduce(lambda x,y:x if x>y else y,liste)
print("Max = ",max)

#20<x<50 ve x%6<=3  reduse
s =  reduce(lambda x,y:x if 20<x<50 and x%6<=3 else y,liste)
print(s)


