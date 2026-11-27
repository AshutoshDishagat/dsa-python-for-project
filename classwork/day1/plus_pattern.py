size = int(input("Enter: "))
mid = size//2

for i in range(size):
    for j in range(size):
        if(j == mid or i ==mid):
            print("* ", end=" ")
        else:
            print("  ",end= " ")

        
    print()            


# Enter: 5
#     *     
#     *     
# * * * * * 
#     *     
#     * 
