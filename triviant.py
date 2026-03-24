import requests


def refractor_sentence(sentence):
    if '&' in sentence:
        sentence = sentence.replace('&quot;', '"').replace("&#039;","'").replace('&amp;','&').replace('&eacute;','é')
    return sentence



def get_question():
    url = 'https://opentdb.com/api.php?amount=1&difficulty=easy'

    response = requests.get(url)

    if response.status_code == 200:
        response = response.json()
        question = response['results'][0]['question']
        question = refractor_sentence(question)

        incorrect_answers = response['results'][0]['incorrect_answers']
        correct_answer = response['results'][0]['correct_answer']

        options = incorrect_answers + [correct_answer]
        options.sort(reverse = True)

        return question, options, correct_answer
    else:
        print(f'Er is iets misgegaan. Status code: {response.status_code}')
        return None, None, None


def display_question(question, options):
    print(question)
    i=1
    for option in options:
        print(f'{i}. {option}')
        i += 1


def get_answer():
    try:
        return int(input("What is your answer?: "))
    except ValueError:
        print("Please enter a valid option number.")
        return get_answer()


def check_answer(chosen_answer, correct_answer_index):
    return chosen_answer == correct_answer_index


def play_game():
    question, options, correct_answer = get_question()
    if question and options and correct_answer:
        display_question(question, options)
        choice = get_answer()
        if check_answer(choice, options.index(correct_answer)+1):
            print("Correct!")
        else:
            print(f'Incorrect! The answer is: {correct_answer}.')
    else:
        play_game()

def main():
    print("Welkom to the trivia game!")
    play_again = True

    while play_again:
        play_game()
        again = input("Do you want to play again? y/n")

        match again:
            case 'y':
                continue
            case 'n':
                print("Thank you for playing!")
                break
            case _:
                print("Invalid input")
                again = input("Do you want to play again? y/n")

main()
