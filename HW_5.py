#1

# correct_pin=1234

# count=3

# while count >0:
#     user_pin=int(input("please enter pin code "))
    
#     if user_pin==correct_pin:
#         print("Access granted")
#         break
#     count-=1
#     if count==0:
#         print("card blocked")

#2
# total=0
# n=int(input("please input a positive integer "))

# for n in range(1,n+1):
#     if n%2 !=0:
#         continue
#     total+=n
    
# print(f"the sum of even numbers is: {total}")
    
    
# #3
txt=input("please input string ")
result=""

for i in txt:
    if i.isdigit():
        continue
    #result+i
    result +=i
print(result)       
