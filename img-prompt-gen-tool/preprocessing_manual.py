import re
import server as s
from spellchecker import SpellChecker
import phonetic as p
from extra import Similarity as e
import language_tool_python
import token_utils as u
class clean:
    def __init__(self):
        # ✅ Start / verify server
        if not s.language_tool_server():
            print("⚠️ Could not start LanguageTool server. Exiting.")
            exit()

        # ✅ Create LanguageTool client that talks to the server
        self.tool = language_tool_python.LanguageTool(
            'en-US',
            remote_server='http://localhost:8081'
        )

        # ✅ Spell Checker
        self.spell = SpellChecker()
        domain_words = ['anime', 'cyberpunk', 'samurai', 'waifu', 'mecha', 'neon', 'manga']
        self.spell.word_frequency.load_words(domain_words)
    def clean(self, text):
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", " ", text)

        for k, v in p.REPLACEMENTS.items():
            pattern = rf"(?<!\w){re.escape(k)}(?!\w)"
            text = re.sub(pattern, v, text)

        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"(\d+)\s*yrs?", r"\1 years", text)
        text = re.sub(r"(\d+)\s*ft", r"\1 feet", text)

        print("\n[After cleaning:]", text)
        return text  # ✅ RETURN CLEANED TEXT
    def token(self, text):
        text = self.clean(text)
        tokens = re.findall(r"[a-zA-Z0-9']+", text)

        english = []
        foreign = []

        for w in tokens:
            wl = w.lower()

            # Hinglish/forced foreign
            if wl in p.FORCE_FOREIGN:
                foreign.append(w)
                continue

            # Spellchecker decides English
            if wl in self.spell:
                english.append(w)
            else:
                foreign.append(w)


        return tokens, english, foreign



    def retokens(self, text):
        tokens, english, foreign = self.token(text)

        output = []
        for word in tokens:
            w = word.lower()

            if w in english:
                output.append(w)
                continue

            if w in p.IMG_PROMPT_HINGLISH:
                output.append(p.IMG_PROMPT_HINGLISH[w])
                continue

            best = self.spell.correction(w)
            if e.distance(w, best) <= 2:
                output.append(best)
            else:
                output.append(w)

        sentence = " ".join(output)

        # ✅ Now use LanguageTool only once:
        return sentence

    def prompt(self,text):
        test=self.retokens(text)
        correct=u.final(test)
        return correct

