import random
import string

def shuffle(string):
    tempList = list(string)
    random.shuffle(tempList)
    return ''.join(tempList)

uppercaseLetter1 = chr(random.randint(65, 90))
uppercaseLetter2 = chr(random.randint(65, 90))
lowercaseLetter1 = chr(random.randint(0, 64))
lowercaseLetter2 = chr(random.randint(0, 64))
digit1 = int(random.randint(0, 9))
digit2 = int(random.randint(0, 9))
punctuationSign1 = random.choice(string.punctuation)
punctuationSign2 = random.choice(string.punctuation)

password = uppercaseLetter1 + uppercaseLetter2 + lowercaseLetter1 + lowercaseLetter2 + str(digit1) + str(digit2) + punctuationSign1 + punctuationSign2
password = shuffle(password)

print(password)