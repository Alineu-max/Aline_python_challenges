def reverse_string(text: str) -> str:

    return text[::-1]
def reverse_string_loop(text: str) -> str:
   
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text
if __name__ == "__main__":
    user_text = input("Enter a word or sentence: ")
    print("\nUsing slicing:", reverse_string(user_text))
    print("Using loop:", reverse_string_loop(user_text))