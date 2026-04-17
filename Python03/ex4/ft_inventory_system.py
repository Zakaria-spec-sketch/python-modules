import sys


def ft_ord(c: str) -> int:
    digits = "0123456789"
    i = 0

    while i < len(digits):
        if c == digits[i]:
            return i
        i = i + 1
    return -1


def parse_arguments(arguments: list[str]) -> dict[str, int]:
    inventory = {}
    i = 0
    while i < len(arguments):
        arg = arguments[i]

        name = ""
        qty = ""
        j = 0
        found_colon = 0

        while j < len(arg):
            if arg[j] == ":":
                found_colon = 1
            else:
                if found_colon == 0:
                    name = name + arg[j]
                else:
                    qty = qty + arg[j]
            j = j + 1

        if name != "" and qty != "":
            number = 0
            k = 0
            valid = 1
            while k < len(qty):
                if qty[k] >= "0" and qty[k] <= "9":
                    number = number * 10 + ft_ord(qty[k])
                else:
                    valid = 0
                k = k + 1

            if valid == 1 and number > 0:
                inventory.update({name: number})

        i = i + 1

    return inventory


def calculate_total(inventory: dict[str, int]) -> int:
    total = 0
    for value in inventory.values():
        total = total + value
    return total


def print_inventory(inventory: dict[str, int], total: int) -> None:
    print("=== Current Inventory ===")

    items = []
    for name, quantity in inventory.items():
        items = items + [(name, quantity)]

    i = 0
    while i < len(items):
        max_index = i
        j = i + 1
        while j < len(items):
            if items[j][1] > items[max_index][1]:
                max_index = j
            j = j + 1

        temp = items[i]
        items[i] = items[max_index]
        items[max_index] = temp

        i = i + 1

    k = 0
    while k < len(items):
        name = items[k][0]
        quantity = items[k][1]

        if total > 0:
            percent = (quantity * 1000 + total // 2) // total
            integer = percent // 10
            decimal = percent % 10
        else:
            integer = 0
            decimal = 0

        if quantity == 1:
            print(name + ": " + str(quantity) + " unit (" +
                  str(integer) + "." + str(decimal) + "%)")
        else:
            print(name + ": " + str(quantity) + " units (" +
                  str(integer) + "." + str(decimal) + "%)")

        k = k + 1


def inventory_stats(inventory: dict[str, int]) -> None:
    most_name = ""
    most_qty = 0
    least_name = ""
    least_qty = 0
    first = 1

    for name, quantity in inventory.items():
        if first == 1:
            most_name = name
            least_name = name
            most_qty = quantity
            least_qty = quantity
            first = 0
        else:
            if quantity > most_qty:
                most_name = name
                most_qty = quantity
            if quantity < least_qty:
                least_name = name
                least_qty = quantity

    print("\n=== Inventory Statistics ===")
    if first == 0:
        if most_qty == 1:
            print("Most abundant: " + most_name +
                  " (" + str(most_qty) + " unit)")
        else:
            print("Most abundant: " + most_name +
                  " (" + str(most_qty) + " units)")
        if least_qty == 1:
            print("Least abundant: " + least_name +
                  " (" + str(least_qty) + " unit)")
        else:
            print("Most abundant: " + most_name +
                  " (" + str(most_qty) + " units)")
    else:
        print("Most abundant: None")
        print("Least abundant: None")


def categorize(inventory: dict[str, int]) -> None:
    categories = {
        "Abundant": {},
        "Moderate": {},
        "Scarce": {}
    }

    for name, quantity in inventory.items():
        if quantity >= 6:
            categories["Abundant"].update({name: quantity})
        elif quantity >= 4:
            categories["Moderate"].update({name: quantity})
        else:
            categories["Scarce"].update({name: quantity})

    print("\n=== Item Categories ===")
    for cat, items in categories.items():
        if len(items) > 0:
            print(cat + ": " + str(items))


def restock(inventory: dict[str, int]) -> None:
    restock_items = []
    for name, quantity in inventory.items():
        if quantity <= 1:
            restock_items = restock_items + [name]

    print("\n=== Management Suggestions ===")
    print("Restock needed: " + str(restock_items))


def dictionary_demo(inventory: dict[str, int]) -> None:
    print("\n=== Dictionary Properties Demo ===")

    print("Dictionary keys: ", end="")
    keys = list(inventory.keys())
    for i in range(len(keys)):
        print(keys[i], end="")
        if i < len(keys) - 1:
            print(", ", end="")
    print()

    print("Dictionary values: ", end="")
    values = list(inventory.values())
    for i in range(len(values)):
        print(values[i], end="")
        if i < len(values) - 1:
            print(", ", end="")
    print()

    if inventory.get("sword") is not None:
        print("Sample lookup - 'sword' in inventory: True")
    else:
        print("Sample lookup - 'sword' in inventory: False")


def main() -> None:
    inventory = parse_arguments(sys.argv[1:])
    total = calculate_total(inventory)

    print("=== Inventory System Analysis ===")
    print("Total items in inventory: " + str(total))
    print("Unique item types: " + str(len(inventory)))

    print_inventory(inventory, total)
    inventory_stats(inventory)
    categorize(inventory)
    restock(inventory)
    dictionary_demo(inventory)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
