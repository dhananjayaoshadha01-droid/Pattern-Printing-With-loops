'''2)  Write a Python program to print the following pattern  using asterisks (*) and spaces.
         *  *  *  *  *

         *  *  *  *

         *  *  *

         *  *

         *

Try Ans'''

for i in range (5):
    for J in range (5-i):
        print("*" ,end=" ")
    print()