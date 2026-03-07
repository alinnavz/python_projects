num_1 = int(input("Введіть перше число: "))
num_2 = int(input("Введіть друге число: "))
do = input("Введіть операцію (+, -, *, /): ")
if do == "+":
    result = num_1 + num_2 
    print(result)
elif do == "-":
    result = num_1 - num_2
    print(result)
elif do == "*":
    result = num_1 * num_2
    print(result)
elif do == "/" :
    if num_2 == 0: print("На нуль ділити не можна")
    else: print(num_1 / num_2)
else:
    print("Невірна операція")



