import csv
from difflib import get_close_matches

# Load data from CSV
def load_data(filename):
    questions = []
    answers = []
    
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            questions.append(row['question'].lower())
            answers.append(row['answer'])
    
    return questions, answers

# Get best response
def get_response(user_input, questions, answers):
    user_input = user_input.lower()
    
    matches = get_close_matches(user_input, questions, n=1, cutoff=0.5)
    
    if matches:
        index = questions.index(matches[0])
        return answers[index]
    else:
        return "Sorry, I don't understand."

# Main chatbot loop
def chatbot():
    questions, answers = load_data("data.csv")
    
    print("Chatbot: Hello! Type 'exit' to quit.")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break
        
        response = get_response(user_input, questions, answers)
        print("Chatbot:", response)

# Run chatbot
chatbot()