from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
# items = MenuItem()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
is_on = True

while is_on:
    choice = input(f"choose your drink {menu.get_items()}: ")

    if choice == "report":
        coffee_maker.report()

    elif choice == "off":
        is_on = False

    elif choice == "profit":
        money_machine.report()

    else:
        drink = menu.find_drink(choice)
        ressources = coffee_maker.is_resource_sufficient(drink)

        if ressources:
            # money_machine.process_coins()
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
