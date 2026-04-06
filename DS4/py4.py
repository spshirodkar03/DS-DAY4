#Day 4

# print('prashantjha00'.isalnum()) 
# print('prashantjha'.isalpha())
# print('sdsdsdsd'.islower())
# print(''.islower()) 
# print('PRASHANTJ'.isupper()) 
# print('My Name Is Prashant'.istitle()) 
# print(''.istitle())
# print(''.isspace())
# print('Hello'.startswith("He"))
# print('Hello'.endswith('lo'))


# print("Prashant".find("z"))
# print("Prashant".index("r"))
# print("Prashant jha".count("a"))


#WA function to check if a key exits in a dict
# use the in operator or the get() method
#sample output:dictionary:{"name":"Alice","age":30}key:"age"
#output:key exits

# def check_key(d, key):
#     if key in d:
#         return "Key exists"
#     else:
#         return "Key does not exist"
# dictionary = {"name": "Alice", "age": 30}
# key = "age"
# print(check_key(dictionary, key))



#WA function to countthe frequency of elements in a list using the dict
#input:[1,2,2,3,4,3,5]

# def count_frequency(list):
#     freq = {}
#     for item in list:
#         if item in freq:
#             freq[item] += 1
#         else:
#             freq[item] = 1
#     return freq
# input_list = [1, 2, 2, 3, 4, 3, 5]
# result = count_frequency(input_list)
# print(result)


# n1=int(input("Enter first value:"))
# n2=int(input("Enter second value:"))
# try:
#     print(n1/n2)
# except:
#     print("cant divide by zero")
# print("To be continue")        


# try:
#     n1=int(input("Enter first value:"))
#     n2=int(input("Enter second value:"))
#     print(n1/n2)
# except ZeroDivisionError:
#     print("cant divide by zero")
# except ValueError:
#       print("Enter only integer value:")
# print("To be continue")   


#Handling multiple different kinds of exception with
#single expert block.
# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError)as message:
#     print(message)   


#The concept of default except block, generly we used
# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError)as message:
#     print("Enter correct number:",message)  
# except:
#     print("This is default part of except block")       


#can we take else block
# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError)as message:
#     print("enter correct number:",message)  
# else:
#     print("everything is okk")  


#finally block willa lways execute whether try block
# try:
#     a=int(input("enter first integer no"))
#     b=int(input("enter second integer no"))
#     print(a/b)
# except (ValueError,ZeroDivisionError)as message:
#     print("enter correct number:",message)  
# finally:
#     print("I will always executed")  


#nested try except block
# try:
#     a=int(input("enter first number"))
#     b=int(input("enter second number"))
#     try:
#         print(a/b)
#     except ZeroDivisionError as msg:
#         print(msg)
# except ValueError as msg:
#     print(msg)        


# (else)(finally)
# try:
#     a=int(input("enter first number"))
#     b=int(input("enter second number"))
#     print(a/b)
# except (ZeroDivisionError, ValueError)as message:
#     print(message) 
# else:
#     print("there are no error in try block")     
# finally:
#     print("I am finally block i always executed whether ")      


# num = input("Enter number: ")
# freq = {}
# for digit in num:
#     if digit in freq:
#         freq[digit] += 1
#     else:
#         freq[digit] = 1
# count = 0
# for value in freq.values():
#     if value > 1:
#         count += 1
# if count == 0:
#     print(-1)
# else:
#     print(count)


#find the second largest elements
# list=[7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])

# while loop
# i=1
# while i<=5:
#     print(i)
#     i=i+1


# username=""
# password=""
# while username !="admin" or password!="admin":
#     username=input("enter username:")
#     password=input("Enter password:")


# name ='programming'
# vowels=['a','e','i','o','u']
# cons=0
# vowel=0
# for i in name:
#     if i in vowels:
#         vowel+=1
#     else:
#         cons+=1
# print(cons)
# print(vowel)  


#WA function to remove all occurrences a specific elements from alist
#sample input;list[1,2,2,3,4,2]and elemnts 2
#output:list[1,3,4]

#Remove all occurences of an element in a list
# def removeEle(list,ele):
#     list1=[]
#     for i in list:
#         if i==ele:
#             list.remove(ele)
#         else:
#             list1.append(i)
#     return list1        
# list=[1,2,2,3,4,2]
# ele=2
# print(removeEle(list,ele))


#WA function to cal the product of all elem in a list
# list=[2,3,4,5]
# def product_list(list):
#     a=1
#     for i in list:
#         a*=i
#     return a
# print(product_list(list))    


#File handling


# f=open("myfile.txt","w")
# print("name of file file:",f.name)
# print("file mode        :",f.mode)
# print("readable         :",f.readable())
# print("writeable        :",f.writable())
# print("file closed      :",f.closed)
# f.close()
# print("file closed      :",f.closed)


#performing write operation4
# f=open("myfile.txt","a") 
# f.write("\n Mumbai is a smart city")
# f.close()
# print("file operation is done")


#inserting list
# f=open("myfile.txt","w")
# mylist=["sneha","pooja","mitesh"]
# f.writelines(mylist)
# f.close()
# print("Written work has done successfully")


#reading data from a file
# f=open("myfile.txt","r")
# print(f.read())
# f.close()

#with statement
# with open("myfile.txt","w")as f:
#     f.write("sneha\n")
#     f.write("pooja\n")
#     f.write("prasad\n")
#     print("file closed:",f.closed)
# print("file closed:",f.closed)    


# with open("myfile.txt","r")as f:
#     content=f.read()
#     print(content)


#reading and wrting binary data
# f1=open("wallpaper.jpg","rb")
# f2=open("you.jpg","wb")
# data=f1.read()
# f2.write(data)
# print("New Image is available with the name:")


#operation with csv file
import csv
f=open("student.csv","a",newline="")
a=csv.writer(f)
# a.writerow(["studentID","rollno","name","mobileno"])

# studentid=int(input("enter student id:"))
# rollno=int(input("enter your roll number"))
# name=input("enter your name:")
# mobileno=int(input("enter your mobile no:"))
# a.writerow([studentid,rollno,name,mobileno])
# print("student record has save")


# import csv
# f=open("studentdata.csv","a",newline="")
# a=csv.writer(f)
# a.writerow(["studentID","rollno","name","mobileno","email","p1","p2","p3","percentage","result"])

# rollno=int(input("enter your no:"))
# name=input("enter your name:")
# mobileno=int(input("enter your no:"))
# p1=int(input("enter marks of p1:"))
# p2=int(input("enter marks of p2:"))
# p3=int(input("enter marks of p3:"))
# email=input("enter from you:")
# total=p1+p2+p3
# percentage= total/3
# if p1 >= 35 and p2 >= 35 and p3 >= 35:
#     result = "Pass"
# else:
#     result = "Fail"
# a.writerow([rollno,name,mobileno,p1,p2,p3,email,total,percentage,result])
# print("student record has save")
