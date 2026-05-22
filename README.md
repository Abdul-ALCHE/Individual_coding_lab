The read_and_clean_file function safely opens essay1.txt and essay2.txt, reading their contents and using try...except and os.path.exists to validate that the files actually exist before trying to process them.

Lists: Used to store the sequential words (words1, words2) so that counting frequencies is accurate.

Sets: Used (set(words1)) to strip duplicates so we can easily calculate the mathematical intersection and union.

Dictionaries: Counter (a built-in dictionary subclass) is used to map each word to the number of times it appeared.

str.maketrans and string.punctuation quickly strip out periods, commas, and quotes, while .lower() ensures that "The" and "the" are counted as the same word.

A for loop iterates through the sorted common words to print their exact frequencies. A while True loop is used to keep the search prompt open until the user chooses to quit.

The program prints formatted reports to the console and uses input() to allow the user to dynamically query specific words.

Imports:
import string: Gives us access to string.punctuation, which is a pre-defined string containing all standard punctuation marks (like !, ., ?, ,). We use this to strip punctuation out of the text so "apple." and "apple" are recognized as the same word.

import os: Provides a way to interact with your operating system. We use os.path.exists() to check if your essay files are actually in the folder before the program tries to open them, preventing the script from crashing.

from collections import Counter: A Counter is a specialized dictionary designed specifically for counting things. Instead of writing a complex loop to count how many times each word appears, Counter(words) does the math instantly.


