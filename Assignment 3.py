s=input("Enter the string:")
def unique_chars(s):
    if len(s) > 128:
        return False

    xyz = []
    for char in s:
        if char in xyz:
            return False
        xyz.append(char)

    return True

print(unique_chars(s))
