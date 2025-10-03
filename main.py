import requests
import random
import html
EDUCATION_CATEGORY_ID = 9

API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY_ID}&type=multiple"

def get_questions():
    response=requests.get(API_URL)
    if response.status_code==200:
        data=response.json()
        if data['response_code']==0 and data['results']:
            return data['results']
    return None
def run_quiz():
    questions=get_questions()
    if not questions:
        print("faliure to fetch questions it is not as easy as it looks to be this great")
        return
    score=0
    print("welcome to la educacion quiz")
    for i,q in enumerate(questions,1):
        question = html.unescape(q['question'])

        correct = html.unescape(q['correct_answer'])

        incorrects = [html.unescape(ans) for ans in q['incorrect_answers']]
        options=incorrects+[correct]
        random.shuffle(options)
        # Display question

        print(f"Question {i}: {question}")

        for idx, option in enumerate(options, 1):

            print(f" {idx}. {option}")
        while True:
            try: 
                choice=int(input("enter your answer between 1-4:  "))
                if 1 <= choice<=4:
                    break
                else:
                    print("(this is a guy you have to read with a moustache accent) please enta a valid option")
            except ValueError:
                print("(this is a guy you have to read with a moustache accent) please enta a valid option")
        # Check answer

        if options[choice - 1] == correct:
            print("✓ Correct!\n")

            score += 1

        else:

            print(f"✗ Wrong! Correct answer: {correct}\n")

    # Final result

    print(f"Final Score: {score}/{len(questions)}")

    print(f"Percentage: {score / len(questions) * 100:.1f}%")

if __name__ == "__main__":

    run_quiz()