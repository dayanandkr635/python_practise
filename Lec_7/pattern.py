# # right angle tringle;

# # outer loop
# # that will hold row number
# for row in range(1,6):
#     for col in range(1,row+1):
#         print("*" , end=" ")
#     print()



# for row in range(5,0,-1):
#     for col in range(row):
#         print("*" , end=" ")
#     print()
    

# for row in range(1,6):
#     for num in range(1,row+1):
#          print(num, end=" ")
#     print()
    
    
    
# for row in range(1,6):
#     for col in range(row):
#         print(row, end=" ")
#     print() 

# for row in range(5,0,-1):
#     for col in range(1,row+1):
#         print(col, end=" ")
#     print()

# right aligned tringle

# for row in range(1,6):
#     # print space before the stars
#     for space in range(6-row):
#         print(" ", end=" ")
#     for star in range (row):
#         print("*", end=" ")
#     print()

# right hollow trindle

# n=5
# for row in range(1,n+1):
#     for col in range(1,row+1):
#         if col==1 or col==row or row==n:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# print A to E in right angle

# for row in range(1,6):
#     for col in range(row):
#         letter=chr(65+col)
#         print(letter, end=" ")
#     print() 
                
# # floyid tringle;
# num=1;
# for row in range(1,6):
#     for col in range(row):
#         print(num, end=" ")
#         num=num+1
#     print()


# for row in range(1,6):
#     for col in range(1,row+1):
#         if(row+col)%2==0:
#             print(1,end=" ")
#         else:
#             print(0,end=" ")
#     print()
            
    