questions = (
    "How many elements are in the periodic tabel?: ",
    "Which animal lays tha largest egg?: ",
    "What is the most aboundant gas in the Earth's atmosphere?: ",
    "How many bones are in the human body",
    "Which planet in the solar system is the hottest?: ",
)

options = (
    ("A. 117", "B 117", "C. 118", "D.119"),
    ("A. Whale", "B. Parrot", "C. Ostrich", "D. Lion"),
    ("A. Nitrogen", "B. o2", "C. Co2", "D. Hydrogen"),
    ("A .206", "B. 207", "C. 208", "D. 209"),
    ("A. Mercury", "B. venus", "C. Earth", "D. Mars"),
)

answers = ("C", "D", "A", "A", "B")
guesses= []
score = 0
question_num = 0

for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    
    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guesses)
    if guess == answers[question_num]:
        score +=1
        print("Correct")
    else:
        print("Incorrect")
        print(f"{answers[question_num]} is the correct answer")   
    
    question_num += 1