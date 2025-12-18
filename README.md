# Chatbot Framework

A rule-based chatbot framework with pattern matching and context management.

## Features
- Pattern-based response matching with regex
- Context-aware conversations
- Intent classification
- Pluggable response handlers

## Usage
```python
from chatbot import Chatbot
bot = Chatbot()
bot.add_pattern(r"hello|hi|hey", "Hello! How can I help you?")
response = bot.respond("Hello there!")
```

## Extending
Add custom patterns with `bot.add_pattern(regex, responses)`.
