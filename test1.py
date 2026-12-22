python_learning = False

sleep = True

question = True

while question != False:
    answer = input("Ти готовий працювати?(так/ні): ")
    if answer == "так":
        print("Тоді вперед")
        break
    elif answer == "ні":
        print('ну добре відпочивай')
        break
    else:
        print('ти точно людина?)')
        break
