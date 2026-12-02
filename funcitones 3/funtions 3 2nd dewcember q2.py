#Q2
def string_modify(string):
    output = ''
    option = int(input('''1. Return all upper case letters
2. Return all lower case letters
3. Return all digits
Select an option from above [ 1 / 2 / 3 ]:'''))
    if option == 1:
        for letter in string:
            if letter.isupper() == True:
                output = output + letter
            else:
                pass
            
    elif option == 2:
        for letter in string:
            if letter.islower() == True:
                output = output + letter
            else:
                pass
            
    elif option == 3:
        for letter in string:
            if letter.isdigit() == True:
                output = output + letter
            else:
                pass
            
    return output

string = input('Enter string:  ')
print(string_modify(string))