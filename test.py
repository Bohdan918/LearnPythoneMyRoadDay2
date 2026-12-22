ipadresscount = int(input("Введіть кількість IP-адрес: "))
ipadres = input("ВведітьIP-адресу (наприклад, 192.168.0): ")
ipadress = ipadres.split(".")
lastnum = int(ipadress[-1])
notdone = '.'.join(ipadress[0:3])

for i in range(ipadresscount):
    print(f'{notdone}.{lastnum}')
    lastnum += 1

