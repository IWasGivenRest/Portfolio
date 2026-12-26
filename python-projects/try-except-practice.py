'''OLD CODE WHEN PRACTICING THAT FAILED'''
# try:
#     def get_input():
#         users_name = input("Enter your name: ")
#         return users_name
#     def check_if_string(x):
#         if str.isalpha(x) == True:
#             print("Success")
#         else:
#             raise TypeError()
#     users_input = get_input()
#     check_if_string(users_input)
# except TypeError:
#         print("You cannot use numbers for your name. Please try again.")
#         get_input()
#         check_if_string(users_input)
# finally:
#     print("Task Complete")







def get_input():
    users_name = input("Enter your name: ")
    return users_name

def check_if_string(x):
    if not str.isalpha(x):
        raise TypeError()
    else:
        print("Success")

# Main loop to keep asking until valid input is provided
while True:
    try:
        users_input = get_input()
        check_if_string(users_input)
        break  # Exit loop if validation passes
    except TypeError:
        print("Error: Please enter a valid name (like 'John' or 'Alice').")
    except ValueError:
        print("Error: Name cannot be empty. Try again.")
