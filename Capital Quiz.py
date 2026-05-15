import random
def quiz(name):
    print(f"\n===Heyy {name} Welcome To Capital Country Quiz=== ")
    data = {
        "Indonesia" : "Jakarta",
        "Bahrain" : "Manama",
        "Malaysia" : "Kuala Lumpur",
        "Philippens" : "Manila",
        "Saudi Arabia" : "Riyadh",
        "Oman" : "Muscat",
        "Syria" : "Damascus",
        "Jamaica" : "Kingston",
        "Uzbekistan" : "Tashkent",
        "Vietnam" : "Hanoi",
    }
    score = 0
    streak = 0
    wrong_streak = 0
    countries = list(data.keys()) 
    random.shuffle(countries)
    for country in countries:
        correct = data[country]
        all_capitals = list(data.values())
        all_capitals.remove(correct)
        wrong_answers = random.sample(all_capitals, 2)
        options = wrong_answers + [correct]
        random.shuffle(options)
        print(f"\nWhat is the capital of {country} : ")
        print("A. ", options[0])
        print("B. ", options[1])
        print("C. ", options[2])
        answer = input("Choose A, B or C : ").upper()
        letters = ["A", "B", "C"]
        chosen_answer = options[letters.index(answer)]
        if chosen_answer == correct :
            print("Correct!!!")
            score += 1
            streak += 1
            wrong_streak = 0
            if streak == 3:
                print("Impressive! 3 in a Row!!!")
            elif streak == 5:
                print("Amazing! 5 in a Row!!!")
            elif streak == 7:
                print("Tremendous! 7 in a Row")
            elif streak == 9:
                print("Unbelivable! 9 in a Row! You're just one question away from getting a perfect streak!!!")
        else :
            print("Wrong!!!")
            print("Correct answer is",data[country]) 
            streak = 0
            wrong_streak += 1
            if wrong_streak == 4 :
                score -= 1
                print("Ohh Noo! 4 wrong in a row! -1 mark")
            elif wrong_streak == 7 :
                score = max(0, score - 1)
                print("Pathetic! 7 wrong in a row! Another -1 mark")
    print(f"\n{name}, Your Final Score =", score,"/",len(data))
    if score == len(data) :
        print("!!...PERFECT GAME...!!")
    elif score >= 8 :
        print("Woahh...You did Excellent!!!")
    elif score >= 6 :
        print("Good Job !!!")
    elif score >= 4 :
        print("You can do Better!")
    else:
        print("Keep Practicing...")
    print(f"\nThanks for playing, {name}!")
name = input("Enter your name : ").title()
while True :
    quiz(name)
    again = input("\nDo you want to play again? (yes/no)").lower()
    if again == "yes" :
        print("\nHere we go again!!!\n")
    elif again == "no" :
        print("\nByyy!!!")
        break 