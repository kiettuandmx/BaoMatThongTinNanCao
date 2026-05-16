dictionary = {"name": "An", "age": 20, "major": "CNTT"}
key = input("Nhap key can xoa: ")
if key in dictionary:
    del dictionary[key]
print(dictionary)
