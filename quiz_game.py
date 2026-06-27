import random
easy_questions = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["A. Lahore", "B. Karachi", "C. Islamabad", "D. Multan"],
        "answer": "C"
    },
    {
        "question": "How many continents are there in the world?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "What color do you get by mixing blue and yellow?",
        "options": ["A. Purple", "B. Green", "C. Orange", "D. Pink"],
        "answer": "B"
    }
]
 
# Medium Questions
medium_questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
        "answer": "B"
    },
    {
        "question": "Who wrote the play 'Romeo and Juliet'?",
        "options": ["A. Charles Dickens", "B. William Shakespeare", "C. Mark Twain", "D. Jane Austen"],
        "answer": "B"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"],
        "answer": "D"
    }
]
 
# Hard Questions
hard_questions = [
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["A. Go", "B. Gd", "C. Au", "D. Ag"],
        "answer": "C"
    },
    {
        "question": "In which year did World War II end?",
        "options": ["A. 1943", "B. 1944", "C. 1945", "D. 1946"],
        "answer": "C"
    },
    {
        "question": "What is the powerhouse of the cell called?",
        "options": ["A. Nucleus", "B. Mitochondria", "C. Ribosome", "D. Cytoplasm"],
        "answer": "B"
    }
]
 
# Difficulty Selection by using function
def diffculty_selection():
    print("=== QUIZ GAME ===")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
 
    level = input("Choose difficulty (1/2/3): ")
 
    if level == "1":
        print("\nEasy Mode Selected!\n")
        return easy_questions
    elif level == "2":
        print("\nMedium Mode Selected!\n")
        return medium_questions
        
    else: 
        print("\nHard Mode Selected!\n")
        return hard_questions
#Ask question using function        
def ask_question(q):
    print(q["question"])
    for option in q["options"]:
        print(option)
    user_ans=input("Enter your answer here (A/B/C/D)")
    if user_ans.upper()==q["answer"]:
        print("Correct!\n")  
        return True 
    else:
        print("Wrong! Correct answer was:", q["answer"])
        return False
def show_result(correct,total):
    wrong=total-correct
    percentage=(correct/total) * 100
    print("Quiz Finished!!")
    print("Correct Answers:", correct)
    print("Wrong Answers:", wrong)
    print("Your Score:", correct, "out of", total)
    print("Percentage: ",percentage,"%")
    if percentage>=50:
        print("You Passed!")
    else:
        print("You Failed!. Try Again!!")
#Main program
questions = diffculty_selection()
random.shuffle(questions)
correct=0
for q in questions:
    result = ask_question(q)
    if result == True:
        correct += 1
 
show_result(correct, len(questions))
 