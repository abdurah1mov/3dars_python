yigindi = 0
sanoq = 0

while True:
    son = int(input("Soni kirting "))
    if son == 0:
        break
    else:
        sanoq += 1
        yigindi += son

print(f"Yigindi : {yigindi}\nSoni : {sanoq}")