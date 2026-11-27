import sys 
from stats import words_in_books
from stats import get_num_chars
from stats import sort_characters

# create a function that reads a text file and returns the text as a string

def get_book_text(filepath):
   with open(filepath , encoding="utf-8") as f :
         return f.read()
     



    



# create a main function that calls the above functions and prints the number of words in the book



def main():
    
    if len(sys.argv) < 2:
        print("Please provide a book file :")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    number_of_words = words_in_books(book_text)
    print(f"The number of words in the book is: {number_of_words}")
    
    character_count = get_num_chars(book_text)
    print(f"The number of characters in the book is: {character_count}")
    
    sorted_characters = sort_characters(character_count)
    print(sorted_characters)
    print_report(book_path, character_count, sorted_characters)
    
#print report 

def print_report(book_path,word_count,sorted_chars):
    print("========BOOKBOT==========")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for char, count in sorted_chars:
        if char.isalpha():
            print(f"{char}: {count}")

    print("============= END ===============")  
    


    

main()