Name: Papa Essuah Amissah
Cohort: D
Brief chosen: Grade checker

run main.py using python main.py

App link: http://localhost:8000/

Test table:
Calculus    English    Statisitics    Expected individual grades    Expected average    Expected final result  
85          90          95              A,A,A                       90.00               Passed
72          75          78              B,B,B                       75.00               Passed
60          65          62              C,C,C                       62.33               Passed
55          50          45              D,D,D                       50.00               Failed
80          70          60              A,B,C                       70.00               Passed


Reflection:
1. The core if/elif/else logic, input variables, and average calculations remain identical. Terminal print() calls transformed into HTML element updates.

2. The app never gave different answers because the mathematical thresholds and conditional branches were ported directly from Python to JavaScript.

3. The AI added responsive CSS styling, input validation (isNaN), and separate card containers. These were helpful, not wrong or unnecessary.

4. Students or teachers could use this. Before real-world deployment, we need better input validation (e.g., checking score limits 0–100) and persistent storage.
