#input a word or a sentence
string = input("Please enter your own String: ")

string2 = ('')
#loop for printing in reverse
for i in string:
    string2 =  i + string2

print("\nThe Oringinal String = ",string)
print('the Reversed String = ',string2)    

if string2 == string :
    print(string,"is a Palindrome!")