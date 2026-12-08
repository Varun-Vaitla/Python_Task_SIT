"""
* 
* * 
* * * 
* * * * 
* * * * * 

"""
for i in range(1,6):
    print("* "*i)

print(".............................")

"""
* * * * * * 
* * * * * 
* * * * 
* * * 
* * 
* 

"""
for i in range(6,0,-1):
    print("* "*i)


print(".............................")

"""
        * 
      * * 
    * * * 
  * * * * 
* * * * * 

"""

for i in range(1,6):
    print("  "*(5-i) + "* "*i)

print(".............................")
"""
* * * * * * 
  * * * * * 
    * * * * 
      * * * 
        * * 
          * 
"""

for i in range(6,0,-1):
    print("  "*(6-i) + "* "*i)

print(".............................")
"""
        * 
      * * * 
    * * * * * 
  * * * * * * * 
* * * * * * * * * 

"""
for i in range(1,6):
    print("  "*(5-i) + "* "*(i*2-1))

print(".............................")
"""
* * * * * * * * * * * 
  * * * * * * * * * 
    * * * * * * * 
      * * * * * 
        * * * 
          * 

"""
for i in range(6,0,-1):
    print("  "*(6-i) + "* "*(2*i-1))

print(".............................")
"""
        * 
      * * 
    * * * 
  * * * * 
* * * * * 

"""

for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
print(".............................")
"""
* * * * * * 
  * * * * * 
    * * * * 
      * * * 
        * * 
          * 

"""
for i in range(6,0,-1):
    for j in range(6-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()

print("..............................")
# for i in range(1,6):
#     print("  "*(5-i) + "* "*(2*i-1))

"""
    *     
   * *    
  *   *   
 *     *  
**********

"""
for i in range(1,6):
    for j in range(1,11):
        if j==5-i+1 or j==5+i-1 or i==5:
            print("*",end="")
        else:
            print(" ",end="")
    print()
