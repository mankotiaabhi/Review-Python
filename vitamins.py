fruits = [
    {
        "name": "Orange",
        "available": True,
        "contains": "Vitamin C",
    },
    {
        "name": "Mango",
        "available": True,
        "contains": "Vitamin K, Vitamin C",
    },
    {
        "name": "Pineapple",
        "available": True,
        "contains": "Vitamin A",
    },
    {
        "name": "Raspberry",
        "available": False,
        "contains": "Vitamin B, Vitamin A",
    },
    {
        "name": "Grapes",
        "available": False,
        "contains": "Vitamin D",
    },
]


def problem1(fruits):
    for fruit in fruits:
        if fruit["available"] == True:
            print(fruit["name"])


def problem2(fruits):
    for fruit in fruits:
        if "Vitamin C" in fruit["contains"]:
            print(fruit["name"])


def problem3(fruits):
    for fruit in fruits:
        if "Vitamin A" in fruit["contains"]:
            print(fruit["name"])


def problem4(fruits):
    res = {}
    for fruit in fruits:
        name = fruit["name"]
        vitamins = fruit["contains"].split(", ")
        for vitamin in vitamins:
            if vitamin not in res:
                res[vitamin] = []
            res[vitamin].append(name)

    res = dict(sorted(res.items(), key=lambda x: x[0]))
    print(res)


def problem5(fruits):
    res = {}
    for fruit in fruits:
        name = fruit["name"]
        vitamins = fruit["contains"].split(", ")
        if name not in res:
            res[name] = []
        for vitamin in vitamins:
            res[name].append(vitamin)

    res = dict(sorted(res.items(), key=lambda x: -len(x[1])))
    arr = list(res.keys())
    print(arr)


# NOTE: Do not change the name of this file

# 1. Get all items that are available
print("1. Available Items")
problem1(fruits)
# 2. Get all items containing only Vitamin C.
print("2. Items containing only Vitamin C")
# 3. Get all items containing Vitamin A.
problem2(fruits)
print("3. Items containing Vitamin A")
# 4. Group items based on the Vitamins that they contain in the following format:
# {
# "Vitamin C": ["Orange", "Mango"],
# "Vitamin K": ["Mango"],
# }

# and so on for all items and all Vitamins.
problem3(fruits)
print("4. Group items based on the Vitamins")
# 5. Sort items based on number of Vitamins they contain.
problem4(fruits)
print("5. Sort items based on number of Vitamins they contain")
problem5(fruits)
