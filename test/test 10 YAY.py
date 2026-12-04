#Дана строка, состоящая из русских слов, набранных заглавными буквами и
#разделенных пробелами (одним или несколькими). Преобразовать каждое слово в
#строке, заменив в нем все последующие вхождения его первой буквы на символ «.»
#(точка). Например, слово «МИНИМУМ» надо преобразовать в «МИНИ.У».
#Количество пробелов между словами не изменять.
s = input("введите")
def transform_string(s):
    result = []
    first_char = ""

    for char in s:
        if char == " ":
            first_char = ""
            result.append(char)
        elif first_char == "":
            first_char = char
            result.append(char)
        elif char == first_char:
            result.append(".")
        else:
            result.append(char)

    return "".join(result)
print(transform_string(s))