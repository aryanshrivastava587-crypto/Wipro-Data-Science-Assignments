# Project 1: Dictionary of People and Facts
facts = {
    "Jeff": "Is afraid of Dogs.",
    "David": "Plays the piano.",
    "Jason": "Can fly an airplane."
}
print("Original Facts:")
for person, fact in facts.items():
    print(person + ":", fact)

facts["Jeff"] = "Is afraid of heights."
facts["Jill"] = "Can hula dance."
print("\nUpdated Facts:")


for person, fact in facts.items():
    print(person + ":", fact)
