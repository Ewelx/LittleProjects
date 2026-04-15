import roll, roll_data

### Probability old weight
# print(roll.calculate_probabilities(roll_data.rolls))

### Probability new weight
# print(calculate_probabilities(roll_data.rolls_boost))

### Make a roll
#print(roll.roll(roll_data.rolls))

### Roll until getting a KG
# print(roll.roll_until_kg(roll_data.rolls))

### Mokuton nature roll
# dict_roll, nb_roll = roll.roll_nature(roll_data.rolls_boost, "mokuton")
# print(dict_roll)
# print("Mokuton obtenu après ", nb_roll, " roll.")

# Mokuton average
# nb_roll, nb_roll_max, nb_roll_min = roll.roll_nature_average(roll_data.rolls_prob, "mokuton", 1000)
# print("Nombre roll moyen pour avoir un mokuton : ", nb_roll)
# print("prix moyen pour avoir un mokuton : ", roll.calculate_price(nb_roll), "euros.")
# print()
# print("Nombre roll minimum pour avoir un mokuton : ", nb_roll_min)
# print("prix '"'minimum'"' pour avoir un mokuton : ", roll.calculate_price(nb_roll_min), "euros.")
# print()
# print("Nombre roll maxmimum pour avoir un mokuton : ", nb_roll_max)
# print("prix '"'maximum'"' pour avoir un mokuton : ", roll.calculate_price(nb_roll_max), "euros.")

# KG average

nb_roll, nb_roll_max, nb_roll_min = roll.roll_kg_average(roll_data.rolls, 10000000)
print("Nombre roll moyen pour avoir un kg : ", nb_roll)
print("prix moyen pour avoir un kg : ", roll.calculate_price(nb_roll), "euros.")
print()
print("Nombre roll minimum pour avoir un kg : ", nb_roll_min)
print("prix '"'minimum'"' pour avoir un kg : ", roll.calculate_price(nb_roll_min), "euros.")
print()
print("Nombre roll maxmimum pour avoir un kg : ", nb_roll_max)
print("prix '"'maximum'"' pour avoir un kg : ", roll.calculate_price(nb_roll_max), "euros.")


# nb_roll, nb_roll_max, nb_roll_min, dict_roll = roll.roll_natures_average(roll_data.rolls, ["mokuton", "sakin", "shoton", "jinton"], 5000)
# print("Nombre roll moyen pour avoir un legendaire : ", nb_roll)
# print("prix moyen pour avoir un legendaire : ", roll.calculate_price(nb_roll), "euros.")
# print()
# print("Nombre roll minimum pour avoir un legendaire : ", nb_roll_min)
# print("prix '"'minimum'"' pour avoir un legendaire : ", roll.calculate_price(nb_roll_min), "euros.")
# print()
# print("Nombre roll maxmimum pour avoir un legendaire : ", nb_roll_max)
# print("prix '"'maximum'"' pour avoir un legendaire : ", roll.calculate_price(nb_roll_max), "euros.")
# print()
# print("Dict roll : ", dict_roll)


# nb_roll, nb_roll_max, nb_roll_min, dict_roll = roll.roll_kg_rare_at_least_average(roll_data.rolls, 1000000)
# print("Nombre roll moyen pour avoir un kg pas nul : ", nb_roll)
# print("prix moyen pour avoir un kg pas nul : ", roll.calculate_price(nb_roll), "euros.")
# print()
# print("Nombre roll minimum pour avoir un kg pas nul : ", nb_roll_min)
# print("prix '"'minimum'"' pour avoir un kg pas nul : ", roll.calculate_price(nb_roll_min), "euros.")
# print()
# print("Nombre roll maxmimum pour avoir un kg pas nul : ", nb_roll_max)
# print("prix '"'maximum'"' pour avoir un kg pas nul : ", roll.calculate_price(nb_roll_max), "euros.")
# print()
# print("Dict roll : ", dict_roll)
total = sum(dict_roll.values())

for nature, count in dict_roll.items():
    percentage = count / total * 100
    print(f"{nature} : {percentage:.2f}%")