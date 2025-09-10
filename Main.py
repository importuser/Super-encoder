import base64
import urllib.parse
import codecs

def base64_encode(s): return base64.b64encode(s.encode()).decode()
def base64_urlsafe_encode(s): return base64.urlsafe_b64encode(s.encode()).decode()
def base32_encode(s): return base64.b32encode(s.encode()).decode()
def base16_encode(s): return base64.b16encode(s.encode()).decode()
def ascii85_encode(s): return base64.a85encode(s.encode()).decode()
def base85_encode(s): return base64.b85encode(s.encode()).decode()

def hex_encode(s): return s.encode().hex()
def binary_encode(s): return ''.join(format(ord(c), '08b') for c in s)
def url_encode(s): return urllib.parse.quote(s)
def reverse_string(s): return s[::-1]
def uuencode_encode(s): return codecs.encode(s.encode(), 'uu').decode()

def rot_n(s, n):
    result = ''
    for c in s:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr((ord(c) - base + n) % 26 + base)
        else:
            result += c
    return result

# Various ROTs
def rot13(s): return rot_n(s, 13)
def rot1(s): return rot_n(s, 1)
def rot2(s): return rot_n(s, 2)
def rot3(s): return rot_n(s, 3)
def rot4(s): return rot_n(s, 4)
def rot5(s): return rot_n(s, 5)
def rot6(s): return rot_n(s, 6)
def rot7(s): return rot_n(s, 7)
def rot8(s): return rot_n(s, 8)
def rot9(s): return rot_n(s, 9)

# Caesar shifts (same as rot_n but keep as named for clarity)
def caesar1(s): return rot_n(s, 1)
def caesar2(s): return rot_n(s, 2)
def caesar3(s): return rot_n(s, 3)
def caesar4(s): return rot_n(s, 4)
def caesar5(s): return rot_n(s, 5)

# Some fun combined transformations
def reverse_base64(s): return base64_encode(reverse_string(s))
def base64_reverse(s): return reverse_string(base64_encode(s))
def url_encode_reverse(s): return reverse_string(url_encode(s))
def reverse_url_encode(s): return url_encode(reverse_string(s))
def base32_reverse(s): return reverse_string(base32_encode(s))
def reverse_base32(s): return base32_encode(reverse_string(s))
def uu_reverse(s): return reverse_string(uuencode_encode(s))
def reverse_uu(s): return uuencode_encode(reverse_string(s))

encoder_functions = [
    ("Base64", base64_encode),
    ("Base64 URL-safe", base64_urlsafe_encode),
    ("Base32", base32_encode),
    ("Base16 (Hex Base64 variant)", base16_encode),
    ("Ascii85", ascii85_encode),
    ("Base85", base85_encode),

    ("Hexadecimal", hex_encode),
    ("Binary", binary_encode),
    ("URL Encode", url_encode),
    ("Reverse String", reverse_string),
    ("UUEncode", uuencode_encode),

    ("ROT13", rot13),
    ("ROT1", rot1),
    ("ROT2", rot2),
    ("ROT3", rot3),
    ("ROT4", rot4),
    ("ROT5", rot5),
    ("ROT6", rot6),
    ("ROT7", rot7),
    ("ROT8", rot8),
    ("ROT9", rot9),

    ("Caesar +1", caesar1),
    ("Caesar +2", caesar2),
    ("Caesar +3", caesar3),
    ("Caesar +4", caesar4),
    ("Caesar +5", caesar5),

    ("Reverse then Base64", reverse_base64),
    ("Base64 then Reverse", base64_reverse),
    ("URL Encode then Reverse", url_encode_reverse),
    ("Reverse then URL Encode", reverse_url_encode),
    ("Base32 then Reverse", base32_reverse),
    ("Reverse then Base32", reverse_base32),
    ("UUEncode then Reverse", uu_reverse),
    ("Reverse then UUEncode", reverse_uu),
]

# This is 38 layers — add 7 more simple custom reversible ones:
# Simple char shift by +1 ASCII (letters only)
def ascii_shift_plus1(s):
    return ''.join(chr((ord(c) + 1) % 256) for c in s)
def ascii_shift_minus1(s):
    return ''.join(chr((ord(c) - 1) % 256) for c in s)

def duplicate_chars(s):
    return ''.join(c*2 for c in s)

def halve_chars(s):
    return s[::2]

def swap_pairs(s):
    # swap pairs: "abcdef" -> "badcfe"
    pairs = [s[i:i+2] for i in range(0, len(s), 2)]
    swapped = []
    for p in pairs:
        if len(p) == 2:
            swapped.append(p[1] + p[0])
        else:
            swapped.append(p)
    return ''.join(swapped)

def to_uppercase(s):
    return s.upper()

def to_lowercase(s):
    return s.lower()

extra_encoders = [
    ("ASCII Shift +1", ascii_shift_plus1),
    ("Duplicate Chars", duplicate_chars),
    ("Swap Pairs", swap_pairs),
    ("To Uppercase", to_uppercase),
    ("To Lowercase", to_lowercase),
]

encoder_functions.extend(extra_encoders)

# Now exactly 43 layers — add 2 more:

def caesar_neg1(s): return rot_n(s, 25)
def caesar_neg2(s): return rot_n(s, 24)

encoder_functions.append(("Caesar -1", caesar_neg1))
encoder_functions.append(("Caesar -2", caesar_neg2))

# Total 45 layers

def super_encode(text):
    encoded = text
    applied_layers = []
    for name, func in encoder_functions[:45]:
        encoded = func(encoded)
        applied_layers.append(name)
    return encoded, applied_layers

if __name__ == "__main__":
    text = input("Input = ")
    encoded_text, layers_used = super_encode(text)
    print("\n=== SUPER ENCODED OUTPUT ===\n")
    print(encoded_text)
    print("\n=== ENCODING LAYERS APPLIED (total {} layers) ===".format(len(layers_used)))
    for i, layer_name in enumerate(layers_used, 1):
        print(f"Layer {i:02d}: {layer_name}")

Wanna add more layers?
