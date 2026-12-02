#Q1
def return_capitals(string):
    output = ''
    for letter in string:
        if letter.isupper() == True:
            output = output + letter
        else:
            pass
    return output

x = input()
print(return_capitals(x))