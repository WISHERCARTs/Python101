def remove_symbols(input_string):

    result = ''
    for i in input_string:
        if  i.isalnum(): #A-Z 0-9
            result += i #ผลลัพธ์กลับไปลูป

    if result:
        return result
    
    else:
        return 'empty'

input_string = input()
print(remove_symbols(input_string))