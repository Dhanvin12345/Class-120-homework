import string
import random

def generate_password(length):
    letters = string.ascii_lowercase + string.ascii_uppercase
    
    password_list = random.sample(letters, length)
    
    random.shuffle(password_list)
    
    password = ''.join(password_list)
    return password

print("Your random password is:", generate_password(10))
