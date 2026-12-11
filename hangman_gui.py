"""Tkinter window for the hangman game in hangman.py."""
print("beni|")
import tkinter as tk

from hangman import MAX_WRONG, STAGES, WORDS, show_word
import random


def take_guess(secret, guessed, wrong, raw):
    """Apply one letter. Returns (guessed, wrong, error). error is None on a real guess."""
    guess = raw.strip().upper()
    if len(guess) != 1 or not guess.isalpha():
        return guessed, wrong, "הקלידו אות אחת (A–Z)."
    if guess in guessed:
        return guessed, wrong, "האות הזו כבר נוסתה."
    guessed = set(guessed)
    guessed.add(guess)
    if guess not in secret:
        wrong += 1
    return guessed, wrong, None


class HangmanApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("איש תלוי")
        self.resizable(False, False)
        self.stage = tk.Label(self, font=("Consolas", 14), justify="left")
        self.stage.pack(padx=16, pady=(12, 4))
        self.word = tk.Label(self, font=("Segoe UI", 22))
        self.word.pack(pady=4)
        self.status = tk.Label(self, font=("Segoe UI", 12))
        self.status.pack(pady=4)
        keys = tk.Frame(self)
        keys.pack(padx=12, pady=8)
        self.buttons = {}
        for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            btn = tk.Button(keys, text=letter, width=3, command=lambda L=letter: self.guess(L))
            btn.grid(row=i // 9, column=i % 9, padx=2, pady=2)
            self.buttons[letter] = btn
        tk.Button(self, text="משחק חדש", command=self.new_game).pack(pady=(4, 12))
        self.new_game()

    def new_game(self):
        self.secret = random.choice(WORDS).upper()
        self.guessed = set()
        self.wrong = 0
        self.over = False
        for btn in self.buttons.values():
            btn.config(state="normal")
        self.status.config(text=f"נותרו {MAX_WRONG} ניסיונות")
        self._draw()

    def guess(self, letter):
        if self.over:
            return
        self.guessed, self.wrong, err = take_guess(self.secret, self.guessed, self.wrong, letter)
        if err:
            self.status.config(text=err)
            return
        self.buttons[letter].config(state="disabled")
        won = all(c in self.guessed for c in self.secret)
        if won:
            self.over = True
            self.status.config(text=f"ניצחת! המילה היא {self.secret}")
        elif self.wrong >= MAX_WRONG:
            self.over = True
            self.status.config(text=f"הפסדת. המילה היא {self.secret}")
        else:
            self.status.config(text=f"נותרו {MAX_WRONG - self.wrong} ניסיונות")
        self._draw()

    def _draw(self):
        self.stage.config(text=STAGES[min(self.wrong, MAX_WRONG)])
        shown = self.secret if self.over and self.wrong >= MAX_WRONG else show_word(self.secret, self.guessed)
        self.word.config(text=shown)


def _selfcheck():
    g, w, err = take_guess("CAT", set(), 0, "c")
    assert err is None and w == 0 and g == {"C"}
    g, w, err = take_guess("CAT", g, w, "z")
    assert err is None and w == 1
    _, _, err = take_guess("CAT", g, w, "c")
    assert err
    _, _, err = take_guess("CAT", g, w, "12")
    assert err


if __name__ == "__main__":
    _selfcheck()
    HangmanApp().mainloop()
