def format_name(f_name, l_name):
    full_name = f_name + ' ' + l_name
    final_name = full_name.title()
    return final_name

print(format_name('LISIUA', 'JAja'))

def function_1(text):
    return text + text

def function_2(text):
    return text.title()

output = function_2(function_1("hello"))
print(output)
