# Lab 5: TLS, Signatures, and Cracking RSA

## Introduction
In this lab, you will explore the foundational concepts of secure communication on the internet. You will mathematically crack a small RSA key to understand why large keys are necessary, act as your own Certificate Authority (CA) to bypass browser security warnings, and inspect a raw TLS handshake.

## Learning Objectives
- Understand the math behind RSA and its vulnerabilities when small key sizes are used.
- Understand the role of Digital Signatures and Certificate Authorities in TLS.
- Learn how to generate SSL/TLS certificates locally and force your OS to trust them.
- Analyze the TLS handshake process.

## Environment Setup
You will need:
- Docker and Docker Compose installed.
- A modern web browser (Chrome, Edge, Firefox).

To start your lab environment:
1. Open a terminal and navigate to the `src` folder.
2. Run `docker-compose up -d` to start the lab container.
3. Open an interactive terminal inside the container to execute all your commands:
   ```bash
   docker exec -it lab5-tls-env sh
   ```
*(Note: all `python` and `openssl` commands in the instructions below must be run inside this container terminal.)*
---

## Part 1: Crack the "Toy" RSA (20 mins)

Asymmetric encryption relies on the fact that multiplying two large prime numbers is easy, but factoring the result back into primes is incredibly hard. In this task, you will play the role of an attacker trying to decrypt a message protected by a trivially small RSA key.

### The Scenario
You have intercepted a secret message $C = 2081$.
You know the target's Public Key:
- $N = 3233$
- $e = 17$

Your goal is to find the prime factors $p$ and $q$ of $N$, calculate the private key $d$, and decrypt the ciphertext $C$.

### Instructions
1. Navigate to the `src` directory of this lab.
2. Open the `rsa_cracker.py` script.
3. Fill in the missing logic where indicated by `TODO` comments.
   - *Hint:* Loop through numbers from 2 to $\sqrt{N}$ to find the prime factors $p$ and $q$.
   - *Hint:* Calculate Euler's totient $\phi(N) = (p-1) \times (q-1)$.
   - *Hint:* Find $d$ such that $(d \times e) \mod \phi(N) = 1$.
   - *Hint:* Decrypt using $M = C^d \mod N$.
4. Run your script:
   ```bash
   python rsa_cracker.py
   ```
5. What is the decrypted message $M$?

---

## Part 2: Be Your Own Certificate Authority (30 mins)

When you connect to a secure website, the server presents a certificate signed by a Trusted Root CA. If the signature is invalid or the CA isn't recognized, your browser blocks the connection. In this part, you will create your own CA, issue a certificate for `localhost`, and force your computer to trust it.

### Step 1: Generate the Keys and Certificate
Using OpenSSL, run the following commands in your terminal:

1. **Generate a Private Key for your Root CA:**
   ```bash
   openssl genrsa -out rootCA.key 2048
   ```
2. **Create the Root CA Certificate (acting as the CA):**
   ```bash
   openssl req -x509 -new -nodes -key rootCA.key -sha256 -days 1024 -out rootCA.pem
   # Just press Enter for the prompts, or put "My Custom CA" for the Common Name.
   ```
3. **Generate a Private Key and a Certificate Signing Request (CSR) for your web server:**
   ```bash
   openssl req -new -newkey rsa:2048 -nodes -keyout server.key -out server.csr
   # IMPORTANT: When prompted for "Common Name (e.g. server FQDN or YOUR name)", enter: localhost
   ```
4. **Sign the Server Certificate using your Root CA:**
   ```bash
   openssl x509 -req -in server.csr -CA rootCA.pem -CAkey rootCA.key -CAcreateserial -out server.crt -days 500 -sha256
   ```

### Step 2: Spin Up a Secure Server
1. We have provided `server.py` in the `src` folder. This script starts a simple HTTPS server using the certificate and key you just generated.
2. Ensure `server.crt` and `server.key` are in the same directory as the script.
3. Run the server:
   ```bash
   python server.py
   ```

### Step 3: The Failure Mode
1. Open your web browser and navigate to `https://localhost:4443`.
2. Observe the giant red warning: **Your connection is not private** (ERR_CERT_AUTHORITY_INVALID).
3. Click "Not Secure" in the URL bar and view the certificate. Notice it says the certificate is not trusted. This happens because your OS doesn't know about `rootCA.pem`.

### Step 4: The Fix (Make your OS trust you)
To get the Green Lock, your host OS (not the Docker container) must trust the Root CA. Because `docker-compose` maps your local directory into the container, the `rootCA.pem` file you generated is already sitting in your local `src` folder on your actual computer.

Add that file to your OS's Trusted Root Certification Authorities store:
- **Windows:** Double-click `rootCA.pem` in your `src` folder -> Install Certificate -> Local Machine -> "Place all certificates in the following store" -> Browse -> "Trusted Root Certification Authorities" -> OK.
- **macOS:** Open Keychain Access -> drag `rootCA.pem` into the "System" keychain -> Double-click it -> Trust -> "Always Trust".

Once installed, restart your browser and navigate to `https://localhost:4443` again.
You should now see the secure lock icon!

---

## Part 3: Inspect the Handshake (10 mins)

Now that you've built the trust chain, let's look at the mechanics of the TLS Handshake.

1. Open your terminal.
2. Run the OpenSSL client tool to connect to a website and print the raw handshake details:
   ```bash
   openssl s_client -connect example.com:443
   ```
3. Scroll up through the output. Try to identify:
   - The **Server Certificate Chain** being sent down.
   - The **Cipher Suite** that was negotiated (e.g., `TLS_AES_256_GCM_SHA384`). This tells you which symmetric algorithm is now being used for the rest of the connection.

## Deliverables
- A screenshot of your terminal showing the successful output of your `rsa_cracker.py` script.
- A screenshot of your browser showing `https://localhost:4443` with the secure connection lock visible.
- The name of the Cipher Suite you observed in Part 3.
