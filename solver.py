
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

class WordleDictionary():
    
    def __init__(self):
        self.__word_list = []
        self.__path_to_file = "word_file.txt"
        self.__load_words()
    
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

def get_words():
    pass

def main():
    pass

if __name__ == "__main__":
    print("Running main...")
    main()
    wd = WordleDictionary()
    print(f"Fetched {len(wd.get_words())} words.")

    