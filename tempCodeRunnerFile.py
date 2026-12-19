import random
subjects = ["shahrukhan", "salman khan", "aamir khan", "ranbir kapoor", "ranveer singh"]
Actions = ["is dancing", "is singing", "is acting", "is running", "is jumping"]
Places = ["in the park", "on the stage", "in the studio", "at the beach", "in the city"]
while True:
    subject = random.choice(subjects)
    action = random.choice(Actions)
    place = random.choice(Places)
    print(f" Breaking news: {subject} {action} {place}.")
    user_input = input("Do you want to generate another sentence? (yes/no): ").strip()
    if user_input.lower() != "yes":
        break
print("Thank you for using the sentence generator!")