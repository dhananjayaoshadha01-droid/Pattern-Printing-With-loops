"""1) Write a Python program to print the following pattern using asterisks (*) and spaces.
         *

         *  *

         *  *  *

         *  *  *  *

         *  *  *  *  *

"""

for i in range (5):
    for J in range(i+1):
        print("*", end=" ")
    print()