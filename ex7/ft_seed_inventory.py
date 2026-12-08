def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    up = seed_type.capitalize()
    if (unit == "packets"):
        print(up, "seeds:", quantity, "availbale") 
    elif (unit == "grams"):
        print(up, "seeds:", quantity, "grams total")
    elif (unit == "area"):
        print(up, "seeds: covers", quantity, "square meters")
