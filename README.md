# AI Chatbot for DSA, Placement Prep & College Queries 🤖

A rule-based/NLP-powered chatbot built with **Flask** and **NLTK**, designed to help students with quick answers on **Data Structures & Algorithms (DSA)**, **placement preparation tips**, and general **college-related queries**.

## 🚀 Features

- Instant responses to student queries across **23 intents**
- Covers three major domains:
  - 📚 DSA concepts and problem-solving guidance
  - 💼 Placement preparation tips and strategies
  - 🎓 General college-related queries
- Lightweight Flask backend for easy deployment
- NLTK-based intent classification and pattern matching

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **NLP:** NLTK (tokenization, stemming/lemmatization, intent matching)
- **Frontend:** HTML, CSS, JavaScript (chat interface)
- **Data:** JSON-based intents file (patterns, tags, responses)

## 📂 Project Structure

```
ai-chatbot/
├── app.py                 # Flask application entry point
├── intents.json            # Intents, patterns & responses (23 intents)
├── chatbot_model.py         # NLTK-based training/prediction logic
├── static/                  # CSS, JS files
├── templates/                # HTML templates
└── requirements.txt          # Python dependencies
```

## ⚙️ Installation & Setup

1. Clone the repository
   ```bash
   git clone https://github.com/jemimoses/<repo-name>.git
   cd <repo-name>
   ```

2. Create a virtual environment (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Download required NLTK data
   ```python
   import nltk
   nltk.download('punkt')
   nltk.download('wordnet')
   ```

5. Run the Flask app
   ```bash
   python app.py
   ```

6. Open your browser at `http://127.0.0.1:5000/`

## 💬 Usage

Type a query related to DSA, placements, or college topics into the chat window, and the bot will respond based on the closest matching intent from its trained set of 23 categories.

## 🔮 Future Scope

- Expand intents to cover more topics and edge cases
- Integrate a more advanced NLP model (e.g., transformer-based) for better accuracy
- Add user query logging for continuous improvement
- Deploy on a cloud platform (Render/Heroku/Railway)

## 👤 Author

**Jemi**
- GitHub: [@jemimoses](https://github.com/jemimoses)

---
⭐ If you found this project helpful, consider giving it a star on GitHub!
