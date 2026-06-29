# markov_chain_text_generator
A Python program that generates random text using a Markov chain built from a `.txt` file.

# What the program does
- Reads a `.txt` file containing text or lyrics
- Cleans the text by removing punctuation and converting everything to lowercase
- Lets you choose the window size (1, 2, or 3)
- Builds a Markov chain (dictionary) from the text
- Randomly selects a starting state
- function takes length of a new sequence(numbe rof words it will have) 
- Generates a new sequence of n words based on the chosen chain order
- Prints the generated text in the terminal

# Markov Chain behavior based on window size
- window size 1 – Next word depends on the current word.
- window size 2 – Next word depends on the previous two words.
- window size 3 – Next word depends on the previous three words.

# Modules Used
- random

# How to Run
```bash
git clone https://github.com/Nikakurashvili/markov_chain_text_generator.git
cd your-repository-name
python markov.py
```

