import sys
import requests
import hashlib

class PasswordChecker:
    def request_api_data(self, query):
        url = "https://api.pwnedpasswords.com/range/" + query
        response = requests.get(url)
        if response.status_code != 200:
            raise RuntimeError(f"error fetching {response.status_code}, check the api and try again")
        return response

    def get_password_leak_count(self, hash , hash_to_check):
        hashes = (line.split(':') for line in hash.text.splitlines())
        for h, count in hashes:
            if h == hash_to_check:
                return int(count)
        return 0

    def pwn_api_check(self, password):
     try:
        #check password if it exists
        shai1_password = hashlib.sha1(password.encode("utf8")).hexdigest().upper()
        first5_char, tail = shai1_password[:5], shai1_password[5:]
        response = self.request_api_data(first5_char)
        return self.get_password_leak_count(response, tail)
     except RuntimeError as e:
         print(f"there was an error: {e}")


def main(arg):
    checker = PasswordChecker()
    for password in arg:
        count = checker.pwn_api_check(password)
        if count:
            print(f"{password} was found {count} times, you should probably change it")
        else:
            print(f"{password} was not found, carry on")
    return "done";

if __name__ == "__main__":
    main(sys.argv[1:])