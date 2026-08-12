from flask import Flask, render_template, request, jsonify
import json
import random
import string
import nltk
from nltk.stem import WordNetLemmatizer

# Download required NLTK data (only runs once, then cached)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

app = Flask(__name__)
lemmatizer = WordNetLemmatizer()

# Load intents
with open('intents.json') as f:
    intents = json.load(f)['intents']


def clean_text(text):
    """Lowercase, remove punctuation, tokenize, lemmatize."""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = nltk.word_tokenize(text)
    return [lemmatizer.lemmatize(token) for token in tokens]


def get_response(user_input):
    """Match user input against intent patterns using word overlap scoring."""
    user_tokens = set(clean_text(user_input))
    best_match = None
    best_score = 0

    for intent in intents:
        for pattern in intent['patterns']:
            pattern_tokens = set(clean_text(pattern))
            overlap = len(user_tokens & pattern_tokens)
            if overlap > best_score:
                best_score = overlap
                best_match = intent

    if best_match and best_score > 0:
        return random.choice(best_match['responses'])

    # fallback intent
    fallback = next((i for i in intents if i['tag'] == 'fallback'), None)
    return random.choice(fallback['responses']) if fallback else "I didn't understand that."


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    if not user_message.strip():
        return jsonify({'response': "Please type something!"})
    response = get_response(user_message)
    return jsonify({'response': response})


if __name__ == '__main__':
    app.run(debug=True)
