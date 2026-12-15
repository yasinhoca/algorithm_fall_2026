import random

liste = [random.randint(0,10) for i in range(1000)]

for i in range(11):
    s = liste.count(i)
    k = int((s - s % 10) / 10)
    str = ""
    for j in range(k):
        str += "H"

    print(i, " sayısı frekansı =", str, s)




