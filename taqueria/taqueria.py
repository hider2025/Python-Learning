items = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
try:
    v = 0
    while True:
        x = input("Item: ").title()
        if x in items:
            n = items[x]
            v = n + v
            print("Total:", f"${v:.2f}")
except KeyError:
    print("غذا موجود نیست")
except EOFError:
    print("the and")
