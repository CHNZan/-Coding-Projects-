#Q3
def seperate(string):
    output = ''
    for letter in string:
        if letter == ' ':
            output = output + '''
'''
        else:
            output = output + letter
    return output

string = input('Enter string: ')
print(seperate(string))