from itertools import count

ip = "192.168.0.1"
for i in ip:
    if i == "8":
        print("Found 8")
    print(i)

print("\n\n")
i = 0
while i <= 10:
    print(i)
    i +=1

for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)

    if i == 7:
        print(i)
        break
    print("TEST")
