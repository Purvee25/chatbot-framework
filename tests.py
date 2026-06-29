from chatbot import Chatbot

def test_greeting():
    bot = Chatbot()
    r = bot.respond("Hello!")
    assert r in ["Hello!", "Hi there!", "Hey! How can I help?"]

def test_custom_pattern():
    bot = Chatbot()
    bot.add_pattern(r"weather", "It's sunny today!")
    assert bot.respond("What's the weather?") == "It's sunny today!"

def test_history():
    bot = Chatbot()
    bot.respond("Hi")
    bot.respond("Bye")
    h = bot.get_history()
    assert len(h) == 4

if __name__ == "__main__":
    test_greeting()
    test_custom_pattern()
    test_history()
    print("All tests passed!")
