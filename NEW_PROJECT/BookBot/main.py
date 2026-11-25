def get_book_text(filepath):
   with open(filepath , encoding="utf-8") as f :
         return f.read()
     
# create a function that counts the words in a text file

def words_in_books(text):
    return len(text.split())




def main():
    book_text = get_book_text("books/frankenstein.txt")
    number_of_words = words_in_books(book_text)
    print(f"The number of words in the book is: {number_of_words}")
    
    

    
    
main()