son = int(input("Soni kiriting "))
tub = True

if son <= 1:
    tub = False
else:
    tub = True

for i in range(2,son):
    if son % i == 0:
        tub = False
        break

if tub:
    print("Tub son ")
else:
    print("Tub emas")