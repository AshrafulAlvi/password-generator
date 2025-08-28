#Make a password Generator that will make a password using how many characters the user wants

import random

all_characters = [
    # Lowercase letters
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',

    # Uppercase letters
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z',

    # Digits
    '0','1','2','3','4','5','6','7','8','9',

    # Symbols
    '!','@','#','$','%','^','&','*','(',')',
    '-','_','=','+','[',']','{','}',';',':',
    ',', '.', '<','>','?','/']

#ask the user for the length of the password
password_length = int(input("Hello user.. How many characters do you want in your password?"))

#generating the password
generate_pass = ''.join(random.choice(all_characters) for i in range(password_length))

#outputting the password to the user
print(f"Your password is: {generate_pass} ")