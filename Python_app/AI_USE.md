Platform used: Gemini

Prompts: 
- Here is my Python program. Build a simple, mobile-friendly web page that does exactly
the same thing. Keep every rule, number and condition from my code the same. Don't add new features: 
print("Grade checker for Calculus, English and Statistics.\n")
#User inputs
c = float(input("Enter score for Calculus: "))
e = float(input("Enter score for English: "))
s = float(input("Enter score for Statistics: "))

if c >= 80: # Grade checker conditionals
  print("\nYou've received an A for Calculus!") # Student gets an A for Calculus
  print("You have passed!\n") # Student passed
elif c >= 70:
  print("\nYou've received a B for Calculus!") # Student gets a B for Calculus
  print("You have passed!\n") # Student passed
elif c >= 60:
  print("\nYou've received a C for Calculus!") # Student gets a C for Calculus
  print("You have passed!\n") # Student passed
else:
  print("\nYou've received a D for Calculus!") # Student gets a D for Calculus
  print("You have failed! Don't be ashamed of yourself, that's your parents' job! \n") # Student failed
if e >= 80:
  print("You've received an A for English!") # Student gets an A for English
  print("You have passed!\n") # Student passed
elif e >= 70:
  print("You've received a B for English!") # Student gets a B for English
  print("You have passed!\n") # Student passed
elif e >= 60:
  print("You've received a C for English!") # Student gets a C for English
  print("You have passed!\n") # Student passed
else:
  print("You've received a D for English!") # Student gets a D for English
  print("You have failed! Don't be ashamed of yourself, that's your parents' job!\n") # Student failed

if s >= 80:
  print("You've received an A for Statistics!") # Student gets an A for Statistics
  print("You have passed!") # Student passed
elif s >= 70:
  print("You've received a B for Statistics!") # Student gets a B for Statistics
  print("You have passed!") # Student passed
elif s >= 60:
  print("You've received a C for Statistics!") # Student gets a C for Statistics
  print("You have passed!") #  Student passed
else:
  print("You've received a D for Statistics!") # Student gets a D for Calculus
  print("You have failed! Don't be ashamed of yourself, that's your parents' job!") # Student failed

sum = c + e + s # Calculate sum of scores
avg = float(sum/3) # Calculate the average score
print(f"\nYour average score in all the 3 courses is: {avg:.2f}") # Prints the average score


if avg >= 80 or avg >= 70 or avg >= 60:
  print("You have passed!") # Student passed

else:
  print("You have failed! Don't be ashamed of yourself, that's your parents' job!") # Student failed

- Pls python code for the webpage
- Pls separate the display for the different courses passed or failed. Also make the fail message red and the passed message blue in comic sans bold