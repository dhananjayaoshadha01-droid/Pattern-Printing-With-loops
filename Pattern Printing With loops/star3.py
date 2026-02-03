"""3)  Write a Python program to print the following pattern using asterisks (*) and spaces.       
                 *

             *  *  *

          *  *  *  *  *

       *  *  *  *  *  *  *

    *  *  *  *  *  *  *  *  *"""
for i in range(5):
    for j in range (5-i-1):
        print(" ", end =" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()