
class PasswordTooShortError(Exception):

    def __init__(self, length, min_length):
        self.length = length
        self.min_length = min_length

    def __str__(self):
        return f'Password too short: {self.length} - the length of pws should >= {self.min_length}'

def check_password():
    password = input("Enter your password: ")
    if len(password) < 8:
        raise PasswordTooShortError(len(password), 8)

if __name__ == '__main__':

    try:
        check_password()
    except Exception as e:
        print(e)
