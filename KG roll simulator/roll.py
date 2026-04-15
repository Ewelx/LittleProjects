import roll_data
import random

# Calculate the probability of getting each KG and display it
def calculate_probabilities(rolls):
    total_weight = sum(rolls.values())
    probabilities = {
        name: (weight / total_weight) * 100 for name, weight in rolls.items()
    }
    return probabilities

# Make a random roll
def roll(rolls):
    total = int(sum(rolls.values()))
    
    roll = random.randint(1, total)
    
    cumulative = 0
    for name, weight in rolls.items():
        cumulative += weight
        if roll <= cumulative:
            return name
    
    return name, roll

# Make a random roll until getting any KG, then return number of roll required
def roll_until_kg(rolls):
    nb_roll = 0
    dict_roll = {}
    temp_name = "none"
    
    while temp_name == "none":
        nb_roll += 1
        temp_name = roll(rolls)
        
        if temp_name in dict_roll:
            dict_roll[temp_name] += 1
        else:
            dict_roll[temp_name] = 1
    
    return dict_roll, nb_roll

# Make a random roll until getting any rare KG, then return number of roll required
def roll_until_kg_rare_at_least(rolls):
    nb_roll = 0
    dict_roll = {}
    temp_name = "none"
    list_kg = ["none", "bakuton", "deiton", "futton", "jitoniron"]

    while temp_name in list_kg:
        nb_roll += 1
        temp_name = roll(rolls)
        
        if temp_name in dict_roll:
            dict_roll[temp_name] += 1
        else:
            dict_roll[temp_name] = 1
    
    return dict_roll, nb_roll, temp_name

# Roll until getting a specific KG, then return number of roll required
def roll_nature(rolls, nature):
    nb_roll = 0
    dict_roll = {}
    temp_name = None
    
    while temp_name != nature:
        nb_roll += 1
        temp_name = roll(rolls)
        
        if temp_name in dict_roll:
            dict_roll[temp_name] += 1
        else:
            dict_roll[temp_name] = 1
    
    return dict_roll, nb_roll

# Roll until getting a KG from a specific list, then return number of roll required
def roll_natures(rolls, natures):
    nb_roll = 0
    dict_roll = {}
    temp_name = None
    
    while temp_name not in natures:
        nb_roll += 1
        temp_name = roll(rolls)
        
        if temp_name in dict_roll:
            dict_roll[temp_name] += 1
        else:
            dict_roll[temp_name] = 1
    
    return dict_roll, nb_roll, temp_name

# Roll until getting a specific KG, repeat this process nb times to return the average roll needed to get the KG plus the highest and lowest roll needed to get it.
def roll_nature_average(rolls, nature, nb):
    nb_rolls = []
    nb_roll_min = None
    nb_roll_max = None
    for i in range(1, nb+1):
        dict_roll, nb_roll = roll_nature(rolls, nature)
        if nb_roll_min == None:
            nb_roll_min = nb_roll
            nb_roll_max = nb_roll
        elif nb_roll_min > nb_roll:
            nb_roll_min = nb_roll
        elif nb_roll_max < nb_roll:
            nb_roll_max = nb_roll
        nb_rolls.append(nb_roll)
        print(i, "/", nb)
    return sum(nb_rolls)/nb, nb_roll_max, nb_roll_min

# Roll until getting a KG from a specific list, repeat this process nb times to return the average roll needed to get the KG plus the highest and lowest roll needed to get it.
def roll_natures_average(rolls, natures, nb):
    nb_rolls = []
    dict_rolls = {}
    nb_roll_min = None
    nb_roll_max = None
    for i in range(1, nb+1):
        dict_roll, nb_roll, name = roll_natures(rolls, natures)
        if nb_roll_min == None:
            nb_roll_min = nb_roll
            nb_roll_max = nb_roll
        elif nb_roll_min > nb_roll:
            nb_roll_min = nb_roll
        elif nb_roll_max < nb_roll:
            nb_roll_max = nb_roll
        nb_rolls.append(nb_roll)
        if name in dict_rolls:
            dict_rolls[name] += 1
        else:
            dict_rolls[name] = 1
        print(i, "/", nb)
    return sum(nb_rolls)/nb, nb_roll_max, nb_roll_min, dict_rolls

# Roll until getting a KG, repeat this process nb times to return the average roll needed to get a KG plus the highest and lowest roll needed to get it.
def roll_kg_average(roll, nb):
    nb_rolls = []
    nb_roll_min = None
    nb_roll_max = None
    for i in range(1, nb+1):
        dict_roll, nb_roll = roll_until_kg(roll)
        if nb_roll_min == None:
            nb_roll_min = nb_roll
            nb_roll_max = nb_roll
        elif nb_roll_min > nb_roll:
            nb_roll_min = nb_roll
        elif nb_roll_max < nb_roll:
            nb_roll_max = nb_roll
        nb_rolls.append(nb_roll)
        print(i, "/", nb)
    return sum(nb_rolls)/nb, nb_roll_max, nb_roll_min

# Roll until getting a KG, repeat this process nb times to return the average roll needed to get a KG plus the highest and lowest roll needed to get it.
def roll_kg_rare_at_least_average(roll, nb):
    nb_rolls = []
    nb_roll_min = None
    nb_roll_max = None
    dict_rolls = {}
    for i in range(1, nb+1):
        dict_roll, nb_roll, name = roll_until_kg_rare_at_least(roll)
        if nb_roll_min == None:
            nb_roll_min = nb_roll
            nb_roll_max = nb_roll
        elif nb_roll_min > nb_roll:
            nb_roll_min = nb_roll
        elif nb_roll_max < nb_roll:
            nb_roll_max = nb_roll
        nb_rolls.append(nb_roll)
        if name in dict_rolls:
            dict_rolls[name] += 1
        else:
            dict_rolls[name] = 1
        print(i, "/", nb)
    return sum(nb_rolls)/nb, nb_roll_max, nb_roll_min, dict_rolls

# Calculate how many euros cost a specific number of roll
def calculate_price(nb_roll):
    return nb_roll * roll_data.ROLL_PRICE

