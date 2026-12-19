# Letter & Word Frequency Counter

This program reads a text file (.txt), calculates the frequency of appearance of every letter and word, and then saves them in the corresponding files `words.txt` and `characters.txt`.

At the same time, for the convenience of the user, it displays on the screen the 10 most frequent letters and the 10 most frequent words in descending order (number of appearances).

## Usage instructions

```
python ergasia.py
```

1. You will be asked to give the name of the text file with the ending `.txt` (necessary) for which you want to use the program (e.g. the `input.txt` that is included as an example).
   - If you don't give the correct ending, you will be asked again for the file name, until the correct input is given.

2. After you give the correct file name, the 10 most frequent letters will be displayed, followed by the 10 most frequent words.
   - The detailed frequencies of the words and letters will be saved alphabetically in the files `words.txt` and `characters.txt` respectively, in the same folder where the program is.
