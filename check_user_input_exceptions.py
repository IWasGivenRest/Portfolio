# get user input and convert to integer.
def get_int_input():
    int(input("Enter a number: "))

# I wanted to use a while loop so that if the user does not put in a correct input it would keep asking until a proper input has been provided.
while True:
    try:
        get_int_input()
        break

# by using int with input its supposed to convert user input into a integer, but I know it can't convert text to integers, so we're using that
# to purposely trigger an error if the user does not put anything that wouldn't be a integer
    except ValueError:
        print("That's not a number! Please try again.")

# Apparently you can have a final resort catch all exception where any other exceptions you didn't specify it will catch it here.
    except Exception:
        print("You messed up so bad, I don't know what happened!!!")
