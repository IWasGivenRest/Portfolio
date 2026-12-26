def even_or_odd(number):
    if number % 2 == 0:
        return 'Is Even'
    else:
        return 'Is Odd'

user_input = input("Give a number: ")

number = int(user_input)

print(even_or_odd(number))
