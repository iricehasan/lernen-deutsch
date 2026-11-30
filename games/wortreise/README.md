# Wortreise

A small pixel-art RPG for learning German from zero to B1. You travel by train from Hamburg (A1) to Köln, Berlin (A2) and München (B1), meet people who greet you and ask your name, and learn words a few at a time from "word ghosts" in the tall grass.

- The text starts in English with German underneath; from Köln on it is German first, and from Berlin the English is hidden behind **EN ?**.
- New words appear only when the current ones are learned (2 correct answers). Learned words come back for spaced review.
- Progress is saved in the browser (localStorage).

## Run

The page loads `words.json`, so serve the folder instead of opening the file directly:

```sh
python3 -m http.server -d games/wortreise 8000
# open http://localhost:8000
```

## Rebuild the word list

```sh
python3 games/wortreise/build_words.py
```

It reads `anki/b1_entries.json` and `anki/translations/` (via `anki/build_deck.py`, which needs `genanki` installed).
