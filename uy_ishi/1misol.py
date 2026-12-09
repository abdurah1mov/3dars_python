ball = float(input("Ballingizni kiriting (0 - 1000) "))

if ball <= 100 and ball >= 90:
    print("Bahongiz 5")
elif ball < 90 and ball >= 70:
    print("Bahongiz 4")
elif ball < 70 and ball >= 50:
    print("Bahongiz 3")
elif ball < 50 and ball >= 0:
    print("Bahongiz 2")
else:
    print("Noto'g'ri ball")