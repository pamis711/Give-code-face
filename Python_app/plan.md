OUTPUT "Grade checker for Calculus, English and Statistics."

// User Inputs
INPUT c (Score for Calculus)
INPUT e (Score for English)
INPUT s (Score for Statistics)

// Calculus conditionals
IF c >= 80 THEN
    OUTPUT "You've received an A for Calculus!"
    OUTPUT "You have passed!"
ELSE IF c >= 70 THEN
    OUTPUT "You've received a B for Calculus!"
    OUTPUT "You have passed!"
ELSE IF c >= 60 THEN
    OUTPUT "You've received a C for Calculus!"
    OUTPUT "You have passed!"
ELSE
    OUTPUT "You've received a D for Calculus!"
    OUTPUT "You have failed! Don't be ashamed, that's your parents' job!"

// English conditionals
IF e >= 80 THEN
    OUTPUT "You've received an A for English!"
    OUTPUT "You have passed!"
ELSE IF e >= 70 THEN
    OUTPUT "You've received a B for English!"
    OUTPUT "You have passed!"
ELSE IF e >= 60 THEN
    OUTPUT "You've received a C for English!"
    OUTPUT "You have passed!"
ELSE
    OUTPUT "You've received a D for English!"
    OUTPUT "You have failed! Don't be ashamed, that's your parents' job!"

// Statistics conditionals
IF s >= 80 THEN
    OUTPUT "You've received an A for Statistics!"
    OUTPUT "You have passed!"
ELSE IF s >= 70 THEN
    OUTPUT "You've received a B for Statistics!"
    OUTPUT "You have passed!"
ELSE IF s >= 60 THEN
    OUTPUT "You've received a C for Statistics!"
    OUTPUT "You have passed!"
ELSE
    OUTPUT "You've received a D for Statistics!"
    OUTPUT "You have failed! Don't be ashamed, that's your parents' job!"

// Calculations
CALCULATE sum = c + e + s
CALCULATE avg = sum / 3

OUTPUT "Your average score in all the 3 courses is: " + avg (formatted to 2 decimal places)

// Overall Average conditionals
IF avg >= 80 OR avg >= 70 OR avg >= 60 THEN
    OUTPUT "You have passed!"
ELSE
    OUTPUT "You have failed! Don't be ashamed, that's your parents' job!"
