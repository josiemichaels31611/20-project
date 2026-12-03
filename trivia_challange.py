import requests
import random
import html

def get_questions():
    url = "https://opentdb.com/api.php?amount=10"
    response = requests.get(url, timeout=10)
    data = response.json()
    return data, response

def print_question(question):
    answers = [question["correct_answer"], *question["incorrect_answers"]]
    random.shuffle(answers)
    prompt = question["question"]
    correct = 0
    incorrect = 0
    print(html.unescape(prompt))
    for idx,val in enumerate(answers):
        print(f"{idx+1}: {val}")
    choice = input("Enter the number of the correct answer: ")
    while choice.isdigit() == False or int(choice) > 4 or int(choice) < 1:
        print("Invalid entry.")
        choice = int(input("Enter the number of the correct answer: "))
    if answers[int(choice)-1] == question["correct_answer"]:
        print("Correct!")
        correct += 1
    else: 
        print("Incorrect.")
        print(f"The correct answer was {question["correct_answer"]}")
        incorrect += 1
    return correct, incorrect
   
def prepare_questions(data):
    question_list = random.sample(data["results"], 5)
    print("Questions randomly chosen.")
    return question_list

def display_question_info(questions):
    question_num = 0
    score = 0
    wrong_answers = 0
    for question in questions:
        question_num += 1
        print(f"""
Question {question_num} of 5
Category: {question["category"]}
Difficulty: {question["difficulty"]}""")
        correct, incorrect = print_question(question)
        if correct == 1:
            score += 1
        if incorrect == 1:
            wrong_answers += 1
        print(f"Current Score: {score}/{question_num}")
        
    return score, question_num, wrong_answers

def print_summary(score, question_num, incorrect):
    percentage = score / question_num * 100
    print(f"""FINAL RESULTS
    Total questions: {question_num}
    Correct Answers: {score}
    Incorrect Answers: {incorrect}
    Percentage Score: {percentage}

    Thanks for playing!""")

def main():
    while True:
        print("WELCOME TO TRIVIA!")
        data, response = get_questions()
        if response.status_code == 200:
            print("Questions successfully gathered.")
        else:
            print("Error occured. Try again later.")
            break
        questions = prepare_questions(data)
        score, question_num, incorrect = display_question_info(questions)
        print_summary(score, question_num, incorrect)
        break

if __name__ == "__main__":
    main()
