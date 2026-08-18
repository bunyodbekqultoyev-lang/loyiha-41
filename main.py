eng_katta = 0
son = int(input("Son kiriting: "))

while son != 0:
    if son > eng_katta:
        eng_katta = son
    son = int(input("Son kiriting: "))

print("Eng katta son:", eng_katta)


n = int(input("N sonini kiriting: "))
i = 1

while i <= n:
    if n % i == 0:
        print(i)
    i += 3


i = 3

while i <= 100:
    print(i)
    i += 3


yigindi = 0
son = int(input("Son kiriting: "))

while son != 0:
    yigindi += son
    son = int(input("Son kiriting: "))

print("Umumiy yig'indi:", yigindi)