def check_password(password, index=0):
    if index == len(password):
        return (0, 0, 0)


    uppercase, digit, special = check_password(password, index + 1)


    value = password[index]

    if value >= 'A' and value <= 'Z':
        uppercase += 1
    elif value >= '0' and value <= '9':
        digit+=1
    elif not (value >= 'a' and value <= 'z'):
        special+=1

    return (uppercase, digit, special)

password = input('Enter password: ')

result = check_password(password)
print(result)
