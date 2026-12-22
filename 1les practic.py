#1
for i in range(1,11):
    print(i)
#2
for i in range(1,16):
    if i % 2 == 0:
        continue
    print(i)
#3
for i in range (1, 6):
    print("Перевіряємо ONU", i)
#4
for i in range(1, 11):
    if i == 7:
        print("Неробоча ONU", i)
        break
#5
for i in range(1, 11):
    if i == 5:
        continue
    print("Перевіряємо ONU", i)
#6
normal = 0
notnormal = 0
for i in range(1, 6):
    signal = float(input(f"Введіть сигнал ONU {i}: "))
    if signal < -27:
        print("ONU", i ,"потребує перевірки")
        notnormal += 1
    else:
        print("ONU", i, "працює нормально")
        normal += 1
print("Нормальні ONU:", normal)
print("Потребують перевірки:", notnormal)
