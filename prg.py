import json
import os
from difflib import get_close_matches

def load_json_base(file_path: str) -> dict:
    if not os.path.exists(file_path):
        data = {
            "questions": [
                {
                    "question": "What is the capital of France?",
                    "answer": "The capital of France is Paris."
                },
                {
                    "question": "What is the largest planet in our solar system?",
                    "answer": "The largest planet in our solar system is Jupiter."
                }
            ],
            "places_to_visit": {
                "cities": {},
                "countries": {}
            }
        }
        save_json_base(file_path, data)
    else:
        with open(file_path, 'r') as file:
            data = json.load(file)
    return data

def save_json_base(file_path: str, data: dict):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)

def find_best_match(user_question: str, questions: list[str]) -> str | None:
    matches = get_close_matches(user_question, questions, n=1, cutoff=0.6)
    return matches[0] if matches else None

def get_answer_for_question(question: str, json_base: dict) -> str | None:
    for q in json_base["questions"]:
        if q["question"] == question:
            return q["answer"]
    return None

def get_places_to_visit(place: str, json_base: dict) -> str | None:
    if place in json_base["places_to_visit"]["cities"]:
        places = json_base["places_to_visit"]["cities"][place]
        return f"Places to visit in {place}: " + ", ".join(places)
    elif place in json_base["places_to_visit"]["countries"]:
        places = json_base["places_to_visit"]["countries"][place]
        return f"Places to visit in {place}: " + ", ".join(places)
    return None

def chat_bot():
    json_base = load_json_base('json_base.json')
    
    while True:
        user_input = input('You: ')
        
        if user_input.lower() == 'quit':
            break

        # Handle places to visit questions
        places_answer = get_places_to_visit(user_input, json_base)
        if places_answer:
            print(f'Bot: {places_answer}')
            continue

        best_match = find_best_match(user_input, [q["question"] for q in json_base["questions"]])
        
        if best_match:
            answer = get_answer_for_question(best_match, json_base)
            print(f'Bot: {answer}')
        else:
            print("Bot: I don't know the answer. Can you teach me?")
            new_answer = input('Type the answer or "skip" to skip: ')
            
            if new_answer.lower() != 'skip':
                json_base["questions"].append({"question": user_input, "answer": new_answer})
                save_json_base('json_base.json', json_base)
                print('Bot: Thank you! I learned a new response.')

if __name__ == '__main__':
    chat_bot()
