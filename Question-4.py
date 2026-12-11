def remove(s):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a


user_str = input("Enter a string: ")
print("Modified string:", remove(user_str))
