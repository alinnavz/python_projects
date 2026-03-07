usd_rate = 43.46
eur_rate = 50.53
print("--Конертор валют--")

ukr = float(input("Скільки грошей переводи: "))

print("У яку валюту: ")
print("1 - USD")
print("2 - EUR")

choise = input("Ваш вибір: ")
if choise == "1":
    result = ukr * usd_rate
    print(f"Отримали: {round(result, 2)} USD")
elif choise == "2":
    result = ukr * eur_rate
    print(f"Отримали: {round(result, 2)} EUR")
else:
    print("Вибір тіки 1 або 2")

