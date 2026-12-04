#Дан символ C, изображающий цифру или букву (латинскую или русскую). Если C
#изображает цифру, то вывести строку «digit», если латинскую букву — вывести
#строку «lat», если русскую — вывести строку «rus».

C = input("че нибудь")

def opred(C):
    if len(C) != 1:
        print("введите ровно один символ")
        C = input("че нибудь")
    RUS = set("йцукенгшщзхъфывапролджэячсмитьбюЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ")
    ENG = set("QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm")
    if C.isdigit():
        print(str("digit"))
    else:
        for i in C:
            if i in RUS:
                print(str("rus"))
            elif i in ENG:
                print(str("lat"))
            else:
                print(str("введите единое"))


opred(C)