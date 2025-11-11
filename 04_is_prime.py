def is_prime(n: int) -> bool:
    if n < 2:
       return False
    for i in range(2, n):
        if n % i == 0: 
             return False
    return True
def is_prime_fast(n: int) -> bool:
    
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True
if __name__ == "__main__":
    test_numbers = [0, 1, 2, 3, 4, 5, 11, 15, 25, 37]
    print("Prime check results:\n")
    for num in test_numbers:
        print(f"{num}: {is_prime(num)} (fast: {is_prime_fast(num)})")
        print("\nTry your own number:")
        user_input = int(input("Enter a number: "))
        print(f"{user_input} is prime? {is_prime_fast(user_input)}")