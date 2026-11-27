from stats import words_in_books
from stats import get_num_chars
from stats import sort_characters

# create a function that reads a text file and returns the text as a string

def get_book_text(filepath):
   with open(filepath , encoding="utf-8") as f :
         return f.read()
     



    



# create a main function that calls the above functions and prints the number of words in the book



def main():
    book_text = get_book_text("books/frankenstein.txt")
    number_of_words = words_in_books(book_text)
    print(f"The number of words in the book is: {number_of_words}")
    
    character_count = get_num_chars(book_text)
    print(f"The number of characters in the book is: {character_count}")
    
    sorted_characters = sort_characters(character_count)
    print(sorted_characters)
    
# create a function that counts the words in a text file    
    


    

main()