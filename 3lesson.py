#1
name = "Bogdan"
print(name[0], name[-1])
#2
ip = "192.168.1.1"
print(ip[-3:], ip[:3])
#3
name = input("Введіть своє імя: ")
print(name.upper(), name.lower())
#4
text = "python"
print(text[::-1])
#5
hobbies = "football,basketball,skate"
hobbies = hobbies.split(',')
for i in range(len(hobbies)):
    print(hobbies[i])
#6
ip = input("Введіть айпі адресу (192.168.10.50): ")
ip = ip.split('.')
print(ip[-1])
print(ip)
