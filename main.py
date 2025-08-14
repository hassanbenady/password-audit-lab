from crackers import crack_MD5, crack_sha1, crack_sha224, crack_sha256, crack_sha384, crack_sha512
from report import generate_report

with open('hash & wordlist files/hash.txt', 'r') as file:
    passwords_to_crack = [line.strip() for line in file]

cracked = []
password = []

with open("hash & wordlist files/wordlist.txt", "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        ch = ligne.strip()
        ch1 = ch.encode()
        if crack_MD5(ch) in passwords_to_crack:
            cracked.append(crack_MD5(ch))
            password.append(ch)
        elif crack_sha1(ch1) in passwords_to_crack:
            cracked.append(crack_sha1(ch1))
            password.append(ch)
        elif crack_sha224(ch1) in passwords_to_crack:
            cracked.append(crack_sha224(ch1))
            password.append(ch)
        elif crack_sha256(ch1) in passwords_to_crack:
            cracked.append(crack_sha256(ch1))
            password.append(ch)
        elif crack_sha384(ch1) in passwords_to_crack:
            cracked.append(crack_sha384(ch1))
            password.append(ch)
        elif crack_sha512(ch1) in passwords_to_crack:
            cracked.append(crack_sha512(ch1))
            password.append(ch)

# Generate the report
print(passwords_to_crack)
print("-------------------------------")
print(cracked)
print("-------------------------------")
print(password)

generate_report(passwords_to_crack, cracked, password)
