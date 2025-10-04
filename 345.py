pizza = {'crust':'toppings','toppings':['mushrooms','extra cheese'],}

print(f"you order a {pizza['crust']}-crust pizza","with the following toppings:")

for topping in pizza["toppings"]:
    print(f"\t{topping}")
    