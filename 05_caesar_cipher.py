def caesar_cipher(text: str, shift: int) -> str:
    result = ""
    shift = shift % 26
    for char in text:
        if char.isalpha():            
            if char.islower():
                new_code = (ord(char) - ord('a') + shift) % 26 + ord('a')
                result += chr(new_code)
            else:                     
                new_code = (ord(char) - ord('A') + shift) % 26 + ord('A')
                result += chr(new_code)
        else:
            result += char   
    return result
if __name__ == "__main__":
    print("Examples:")
    print(caesar_cipher("abc", 3))            
    print(caesar_cipher("xyz", 2))            
    print(caesar_cipher("Hello, World!", 5))   

    
    print("\nYour own message:")
    message = input("Enter text: ")
    shift = int(input("Enter shift number: "))
    encoded = caesar_cipher(message, shift)
    print("Encoded message:", encoded)