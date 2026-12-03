"""
* 
* * 
*   * 
*     * 
*       * 
*         * 
*           * 
*             * 
*               * 
* * * * * * * * * * 
"""

for i in range(1,11):
    for j in range(1,i+1):
        if j==1 or j==i or i==10:
          print("*",end=" ")
        else:
           print(" ",end=" ")
    print()