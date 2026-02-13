'''TASK 1:'''
'''Write a program that takes favourite food names as input and print:
the middle 3 characters of the string
the last 2 characters of the string'''

food = input("Enter the favourite food name: ")

middleChar = len(food) // 2
print(middleChar)

outpu1 = food[middleChar-1:middleChar+2]
print(outpu1)

last2Chars = food[-2:]
print(last2Chars)

'''TASK 2:'''
''' Write a program that:
takes a input as a sentence
Convert it to Lowercase
Replace all the spaces with underscores
Prints the new string'''

str1 = input("Enter the sentence you want to add: ")
output1 = str1.lower()
print(output1)

outpu2 = str1.replace(" ", "_")
print(outpu2)





'''TASK 3:'''
'''Mini Project: Emoji Converter'''
'''Code Example:'''
'''msg = input("Enter a message: ")
msg = msg.replace(":)","😊")
msg = msg.replace(":(","😞")
msg = msg.replace(":D","😁")
msg = msg.replace(";)","😉")

print(msg)'''
msg = input("Enter the message for the emoji converter: ")

msgOut = msg.replace(":)","😊")
print(msgOut)

msgOut1 = msg.replace(":(","😞")
print(msgOut1)

msgOut2 = msg.replace(":D","😁")
print(msgOut2)

msgOut3 = msg.replace(";)","😉")
print(msgOut3)




'''TASK 4:'''
'''Write a program that takes a sentence and prints
Total characters length
Uppercase version
LowerCase Version'''

sentOut = input("Enter the sentence of choice: ")

lenString = len(sentOut)
print(lenString)

upperString = sentOut.upper()
print(upperString)

lowerString = sentOut.lower()
print(lowerString)






