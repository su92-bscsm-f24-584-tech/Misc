import spacy
nlp = spacy.load("en_core_web_sm")
import phonetic as p
import random

def build_prompt(text):
    doc = nlp(text)

    subject_words = []
    hair = None
    eyes = None
    age = None
    style = None
    background = None
    action = None

    for token in doc:
        w = token.text.lower()

        if w in p.HAIR_COLORS:
            hair = w + " hair"
            continue

        if w in p.EYE_COLORS:
            eyes = w + " eyes"
            continue

        if w.isdigit():
            age = w + "-year-old"
            continue

        if w in p.action:
            action = w
            continue

        if w in p.STYLES:
            style = w
            continue

        if w in p.BACKGROUND:
            background = w
            continue

                # Only meaningful subject nouns (avoid generic words)
        if token.pos_ == "PROPN":
                    subject_words.append(token.text)  # KEEP ORIGINAL SPELLING
                    continue

                # For normal nouns: filter garbage words, use lemma
        if token.pos_ == "NOUN" and w not in p.SUBJECT_BLACKLIST:
            subject_words.append(token.lemma_)  # clean grammar noun form
            continue

            # Create subject phrase:
    subject = " ".join(subject_words) if subject_words else "character"

    attributes = [v for v in [age, eyes, hair] if v]
    seed = abs(hash(subject.lower())) % 100000  # Stable identity

    return action, subject, attributes, background, style, seed

def final(text):
    action, subject, attributes, background, style, seed = build_prompt(text)

    if not action:
        action = ""

    # Format attributes# Format attributes correctly
    if len(attributes) == 0:
        attr_text = ""
    elif len(attributes) == 1:
        attr_text = f"with {attributes[0]}"
    elif len(attributes) == 2:
        attr_text = f"with {attributes[0]} and {attributes[1]}"
    else:
        attr_text = "with " + ", ".join(attributes[:-1]) + f", and {attributes[-1]}"


    # Construct sentence
    sentence = f"Generate an anime image of {subject}"

    if action:
        sentence += f" who is {action}"

    if attr_text:
        sentence += f" {attr_text}"

    if background:
        sentence += f", in a {background}"

    if style:
        sentence += f", styled as {style}"

    sentence += f". --seed {seed}"

    return sentence
