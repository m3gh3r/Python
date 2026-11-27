def words_in_books(text):
    return len(text.split())


#add a function that accepts book text and return a dict[str, int] 


def get_num_chars(text):
    chars = {}
    
    for char in text.lower():
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1
            
    return chars

# count the letters in the text and return a dict[str, int] sorted by the number of occurrences of each letter

def sort_characters(character_count):
    return sorted(character_count.items(), key=lambda x: x[1], reverse=True)