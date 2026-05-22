import string
import os
from collections import Counter

def read_and_clean_file(filename):
    """
    This function is used to read the file, convert it to lowercase (to avoid missing letters due to case difference), remove punctuations (as they are characters when you split the words), and return a list of words.
    """
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found. Kindly ensure the file is in the same directory.")
        return None

    try:
        with open(filename, 'r', encoding="utf-8") as file:
            text = file.read()

        """
        String manipulation: Convert text/words to lowercase and remove punctuations.
        """

        text = text.lower()
        translator = str.maketrans('', '', string.punctuation)
        clean_text = text.translate(translator)

        # Split text into a list of words
        words = clean_text.split()
        return words
    except Exception as e:
        print(f"An unexpected error has occurred while reading file {filename}: {e}")
        return None

def locate_common_words(words1, words2):
    """
    Function to find words that both essays have in common and print how frequent they appear.
    """

    # Count frequencies using dictionary-like Counter
    count1 = Counter(words1)
    count2 = Counter(words2)

    # Use the intersection method of sets to locate common words from both essays
    common_words = set(words1).intersection(set(words2))

    print("\n--- Common Words and their Frequencies ---")
    if not common_words:
        print("No common words found between both essays")
    else:
        for word in sorted(common_words):
            print(f"Word: '{word}' | Essay 1: {count1[word]} time(s) | Essay 2: {count2[word]} time(s)")

def check_plagiarism(words1, words2):
    """
    Calculate the plagiarism percentage (%) using set operation (Intersection / Union)
    """

    set1 = set(words1)
    set2 = set(words2)

    intersection = set1.intersection(set2)
    union = set1.union(set2)

    # Handle instance where both essays might be empty
    if len(union) == 0:
        return 0.0, False

    plagiarism_percent = (len(intersection) / len(union)) * 100
    is_plagiarized = plagiarism_percent >= 50.0

    print("\n--- Plagiarism Report ---")
    print(f"Common words (Intersection): {len(intersection)}")
    print(f"Total Unique Words (Union: {len(union)})")
    print(f"Plagiarism Percentage: {plagiarism_percent:.2f}%")

    if is_plagiarized:
        print("Conclusion: PLAGIARISM HAS BEEN DETECTED (50% or more)")
    else:
        print("Conclusion: NO PLAGIARISM HAS BEEN DETECTED (Lower than 50%)")

def search_word(word, words1, words2):
    """
    Function to search for a specific word in both essays.
    Result should return Ture is word is found in BOTH, otherwise return False.
    """

    # Validation and cleaning of input word
    word = word.strip().lower().strip(string.punctuation)

    if not word:
        print("Invalid input. Kindly input a valid word.")
        return False

    count1 = words1.count(word)
    count2 = words2.count(word)

    print(f"\n--- Search Results for '{word}':")
    print(f"Occurrences in Essay 1: {count1}")
    print(f"Occurrences in Essay 2: {count2}")

    # Check for the appearance of the word in both essays
    if count1 > 0 and count2 > 0:
        return True
    else:
        return False

def main():
    print("--- Welcome to the Plagiarism Checker Program ---")

    # Load and Process the data
    essay1_words = read_and_clean_file("essay-1.txt")
    essay2_words = read_and_clean_file("essay-2.txt")

    # Stop executing program if files are missing
    if essay1_words is None or essay2_words is None:
        print("Exiting program due to missing files")
        return

    # Find and display common words
    locate_common_words(essay1_words, essay2_words)

    # Calculate and Display the plagiarism percentage (%)
    check_plagiarism(essay1_words, essay2_words)

    # Interactive loop for searching specific words
    while True:
        print("\n--- Word Search ---")
        user_word = input("Enter a word to search (or type 'QUIT' to exit program): ")

        if user_word.strip().upper() == 'QUIT':
            print("Exiting the Plagiarism Checker program. Goodbye!")
            break

        found_in_both = search_word(user_word, essay1_words, essay2_words)
        print(f"Is word found in both essays? {found_in_both}")

if __name__ == "__main__":
    main()