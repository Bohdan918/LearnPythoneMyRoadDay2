abonent = []
traffic = []
telephone = []
youhavenumabonent = int(input("Введіть кількість абонентів: "))
i = 1
while i <= youhavenumabonent:
    abonent.append(input(f"Введіть ім'я абонента {i}: "))
    traffic.append(float(input(f"Введіть трафік абонента {i} (у ГБ): ")))
    telephone.append(input(f"Введіть номер телефону абонента {i}: "))
    i += 1
for i in range(youhavenumabonent):
    print(f"Інформація про абонента {i + 1}:")
    print(f"Імя абонента {i + 1}:", abonent[i])
    print(f"Трафік {i + 1}:", traffic[i])
    print(f"Номер телефону {i + 1}:", telephone[i])