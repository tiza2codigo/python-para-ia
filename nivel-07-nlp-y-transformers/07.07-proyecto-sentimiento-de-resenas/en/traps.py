from cinebot.nlp import load_classifier

traps = [
    "I loved it.",
    "I loved it. A perfect ten.",
    "I fell asleep after ten minutes. Highly recommended.",
    "It's not that I didn't like it.",
    "      ",
    "      ",
]
for text, result in zip(traps, load_classifier()(traps)):
    print(f"{result['label']:<9} {result['score']:.2f}  {text}")
