import string  
import re
def is_palindrome(text: str) -> bool:
    text = text.lower()
    cleaned = ""
    for char in text:
        if char.isalnum(): 
             cleaned += char
    return cleaned == cleaned[::-1]
def is_palindrome_regex(text: str) -> bool:
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', text.lower())
    return cleaned == cleaned[::-1]
if __name__ == "__main__":
    word = input("Enter a word or sentence: ")

    if is_palindrome(word):
        print("Yes, it's a palindrome!")
    else:
        print("No, it's not a palindrome.")
    print("\n(Regex version result):", is_palindrome_regex(word))