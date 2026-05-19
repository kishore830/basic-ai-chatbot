import nltk
from nltk.stem import WordNetLemmatizer
from difflib import get_close_matches

knowledge_base = {
    "hello": "Hi, How can i help you?",
    "hi" : "Hello",
    "how are you": "I am fine.",
    "what is java": "Java is OOP language.",
    "bye": "Goodbye!",
    "What is your favourite car:":"Mahindra xev"
}

lemmatizer = WordNetLemmatizer()

""" processed text """
def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    
    words = [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]
    
    return " ".join(words)

"""response logic"""
def chatbot_response(user_input):
    processed_input = preprocess(user_input)
    
    if processed_input in knowledge_base:
        return knowledge_base[processed_input]
    
    possible_matches = get_close_matches(
        processed_input,
        knowledge_base.keys(),
        n = 1,
        cutoff=0.5
    )
    
    return "Sorry I didn't understand that"

print("Chatbot started")

while True:
    
    user_input = input("You: ")
    
    response = chatbot_response(user_input)
    
    print("Bot:",response)
    
    if user_input.lower() == "bye":
        break