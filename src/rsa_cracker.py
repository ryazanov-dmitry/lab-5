import math

def rsa_cracker(N, e, C):
    print(f"Intercepted Ciphertext: {C}")
    print(f"Public Key (N, e): ({N}, {e})")
    print("Attempting to crack RSA...\n")

    # Step 1: Find prime factors p and q of N
    p = 0
    q = 0
    # TODO: Loop from 2 up to the square root of N to find p and q.
    # Hint: If N % i == 0, then i is a factor. Let p = i and q = N // i.
    for i in range(2, int(math.sqrt(N)) + 1):
        pass # replace with your logic
        # if ...
        #     p = ...
        #     q = ...
        #     break

    if p == 0:
        print("Failed to find factors.")
        return

    print(f"[+] Found prime factors. p = {p}, q = {q}")

    # Step 2: Calculate Euler's totient phi(N)
    # TODO: Calculate phi(N) = (p - 1) * (q - 1)
    phi_N = 0 # Replace with your calculation

    print(f"[+] Calculated phi(N) = {phi_N}")

    # Step 3: Find the Private Key d
    # TODO: d is the modular multiplicative inverse of e mod phi(N)
    # This means (d * e) % phi_N == 1
    # Since the numbers are small, you can use a simple brute-force loop.
    d = 0
    # for i in range(1, phi_N):
    #     if (i * e) % phi_N == 1:
    #         d = i
    #         break

    print(f"[+] Found Private Key d = {d}")

    # Step 4: Decrypt the message
    # TODO: M = C^d mod N
    # In Python, you can use pow(base, exp, mod) for efficient calculation.
    M = 0 # Replace with your calculation

    print(f"\n[!] SUCCESS! Decrypted Message M = {M}")

if __name__ == "__main__":
    N = 3233
    e = 17
    C = 2081

    # Run the cracker
    rsa_cracker(N, e, C)
