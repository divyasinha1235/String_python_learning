str = "divya sinha"
print(str.upper())

print(str.lower())

"Here capitalize is used to convert the first letter of the string to uppercase"
print(str.capitalize()) #output: Divya sinha

"Here title is used to convert the first letter of each word to uppercase"
print(str.title()) #output: Divya Sinha

"Here swapcase is used to convert the lowercase letters to uppercase and uppercase letters to lowercase"
print(str.swapcase()) #output: DIVYA SINHA

"Here replace is used to replace the letter a with A"
print(str.replace("a","A")) #output: DivyA sinhA

"Here count is used to count the number of a in the string"
print(str.count("a")) #output: 2

"Here find is used to find the index of the first occurrence of the substring nh"
print(str.find("nh")) #output: the nh string found at index 8 but if not found it will return -1 and the search is case sensitive it will be different for nh and NH


'''-----------------------------------------------------------------------------------'''
'''ESCAPE SEQUENCE'''
print("Hello World") #Normal Text

print("Hello\nWorld") #It is used for New Line

print("Hello\tWorld") #It is used a tab space (like how we use TAB for the space)


