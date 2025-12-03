import re
import random
from collections import deque

class Chatbot:
    def __init__(self, name="Bot"):
        self.name = name
        self.patterns = []
        self.context = {}
        self.history = deque(maxlen=50)
        self.fallback_responses = ["I'm not sure I understand.", "Could you rephrase that?", "Tell me more about that."]
        self._add_defaults()

    def _add_defaults(self):
        self.add_pattern(r"\b(hello|hi|hey|greetings)\b", ["Hello!", "Hi there!", "Hey! How can I help?"])
        self.add_pattern(r"\b(bye|goodbye|see you)\b", ["Goodbye!", "See you later!", "Take care!"])
        self.add_pattern(r"\b(thanks|thank you)\b", ["You're welcome!", "Happy to help!", "Anytime!"])
        self.add_pattern(r"\bhow are you\b", ["I'm doing well, thanks!", "Great, thanks for asking!"])
        self.add_pattern(r"\bwhat is your name\b", [f"I'm {self.name}!", f"My name is {self.name}."])
        self.add_pattern(r"\bhelp\b", ["I'm here to help! What do you need?", "Sure, what can I assist you with?"])

    def add_pattern(self, pattern, responses):
        if isinstance(responses, str):
            responses = [responses]
        self.patterns.append({"pattern": re.compile(pattern, re.IGNORECASE), "responses": responses})

    def set_context(self, key, value):
        self.context[key] = value

    def get_context(self, key, default=None):
        return self.context.get(key, default)

    def _find_intent(self, text):
        keywords = {"greeting": ["hello","hi","hey"], "farewell": ["bye","goodbye"], "question": ["what","how","why","when","where","who"], "gratitude": ["thanks","thank"], "help": ["help","assist","support"]}
        text_lower = text.lower()
        for intent, words in keywords.items():
            if any(w in text_lower for w in words):
                return intent
        return "unknown"

    def respond(self, user_input):
        self.history.append({"role": "user", "text": user_input})
        intent = self._find_intent(user_input)
        self.set_context("last_intent", intent)
        for entry in self.patterns:
            if entry["pattern"].search(user_input):
                response = random.choice(entry["responses"])
                self.history.append({"role": "bot", "text": response})
                return response
        response = random.choice(self.fallback_responses)
        self.history.append({"role": "bot", "text": response})
        return response

    def get_history(self, n=10):
        return list(self.history)[-n:]

if __name__ == "__main__":
    bot = Chatbot("Aria")
    for msg in ["Hello!", "What is your name?", "How are you?", "Tell me a joke", "Thanks!", "Bye"]:
        print(f"User: {msg}")
        print(f"Bot: {bot.respond(msg)}\n")
