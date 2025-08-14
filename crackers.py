import hashlib

def verif_type(ch):
    if len(ch) == 32:
         return "MD5"
    elif len(ch) == 40:
         return "SHA-1"
    elif len(ch) == 56:
         return "SHA-224"
    elif len(ch) == 64:
         return "SHA-256"
    elif len(ch) == 96:
         return "SHA-384"
    elif len(ch) == 128:
         return "SHA-512"
    else:
         return "none"

def crack_MD5(ch):
    md5_hash = hashlib.md5()
    md5_hash.update(ch.encode())
    return md5_hash.hexdigest()

def crack_sha1(ch):
     return hashlib.sha1(ch).hexdigest()

def crack_sha224(ch):
    return hashlib.sha224(ch).hexdigest()

def crack_sha256(ch):
     return hashlib.sha256(ch).hexdigest()

def crack_sha384(ch):
     return hashlib.sha384(ch).hexdigest()

def crack_sha512(ch):
     return hashlib.sha512(ch).hexdigest()
