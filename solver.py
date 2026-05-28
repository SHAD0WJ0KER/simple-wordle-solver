
# import argparse

# parser = argparse.ArgumentParser(
#     prog="Simple-Wordle-Solver",
#     description="Program that helps you solve today's wordle challenge.",
# )
# parser.add_argument(
#     "-it",
#     "--interactive", 
#     help="Don't end the programme at the end. Wait for next input. Use this flag when you want to keep updating the result."
# )
from enum import StrEnum

class LetterColor(StrEnum):
    YELLOW = "Y"
    BLACK = "B"
    GREEN = "G"

class Guess():
    def __init__(self, letter, index):
        self.letter = letter
        self.index = index
    
    def __eq__(self, other):
        if type(other) is type(self):
            return other.letter == self.letter and other.index == self.index
        
        return NotImplemented
    

class WordleDictionary():
    
    def __init__(self):
        self.__word_list = []
        self.__black_letters = set()
        self.__yellow_letters : set[Guess] = set()
        self.__green_letters : set[Guess] = set()
        self.MAX_CHARACTERS = 5
        
        self.__path_to_file = "word_file.txt"
        self.__load_words()
        
    def add_guess(self, word : str, letter_color : list):
        assert type(word) == str
        assert type(letter_color) == list
        
        for ind, (letter, color) in enumerate(zip(word,letter_color)):
            if color == LetterColor.GREEN:
                self.__green_letters.add(Guess(letter, ind))
            elif color == LetterColor.YELLOW:
                self.__yellow_letters.add(Guess(letter, ind))
            else:
                # we dont care about their index, they are NOT in the word at all
                self.__black_letters.add(letter)
    
    def calculate_best_guess(self):
        best_guesses = []
        temp = []
        for word in self.__word_list:
            bool_add = True
            for l in self.__black_letters:
                if l in word:
                    bool_add = False
                    break
            if not bool_add:
                continue
            # check green letters
            for gl in self.__green_letters:
                if word[gl.index] != gl.letter:
                    bool_add = False
                    break
            if not bool_add:
                continue
            # check yellow letters
            for yl in self.__yellow_letters:
                if not (yl.letter in word and yl.letter != word[yl.index]):
                    bool_add = False
                    break
            if bool_add:
                best_guesses.append(word)
        return best_guesses
    
    def __load_words(self):
        try:
            with open(self.__path_to_file, "r") as file:
                self.__word_list = file.readlines()
            return
        except FileNotFoundError as e:
            print("File doesn't exist! Making one.")
        except Exception as e:
            print("Unexpected error while trying to read word file!")
            raise
        
        # Get words from scratch
        from english_words import get_english_words_set
        temp_words = get_english_words_set(
            sources = ["web2"], # options are gcide and web2 
            alpha = True,  # remove non-alphanumeric removed, e.g. "-", "'"
            lower=True, # all letters should be lowercase
        )
        for word in temp_words:
            if len(word) == 5: # change to fit custom cases and games
                self.__word_list.append(word)
        
        # store the words
        self.__store_words()        
        
    def __store_words(self):
        with open(self.__path_to_file, "w") as file:
            for word in self.__word_list:
                file.write(f"{word}\n")
    
    def get_words(self):
        return self.__word_list
    
    def 

def main():
    pass

if __name__ == "__main__":
    print("Running main...")
    main()
    wd = WordleDictionary()
    print(f"Fetched {len(wd.get_words())} words.")

    