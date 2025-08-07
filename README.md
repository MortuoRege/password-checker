# Password Leak Checker 

This is a simple Python script that checks whether your passwords have been exposed in data breaches.

It uses the [Pwned Passwords API](https://haveibeenpwned.com/API/v3#PwnedPasswords) to safely check if a password has appeared in leaked databases — without sending the full password to the internet.

## Requirements

- Python 3.x
- Internet connection (to access the API)

## How to Use

1. Open your terminal.
2. Navigate to the folder containing the script.
3. Run the script like this:

```bash
python name_of_the_file.py password1 password2 password3
```
The script hashes your password using SHA-1 and sends only the first 5 characters of the hash to the API (k-anonymity model).
This ensures your actual password is never fully exposed online.
