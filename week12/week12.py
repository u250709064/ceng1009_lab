"""
#1
list1=[1,2,3,4]
list2=["red","green","black"]
list3=list1+list2
print(list3)

#2
list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]
def myfunction(list1,list2):
  for i in list1:
      if i in list2:
          print(i)
print(myfunction(list_a,list_b))


#3
def palindrome(a):
    reversed_list=[]
    for i in a:
        reversed_list.insert(0,i)
    if a==reversed_list:
        print("Palindrome")
    else:
        print("Not Palindrome")
list1=[1, 2, 3, 2, 1]
palindrome(list1)

#4
def second_largest(arr):
    largest=max(arr)
    second=None
    for i in arr:
        if i !=largest:
            if second== None or i > second:
                second=i
    return second
list1=[1, 2, 3, 4, 5]
print(second_largest(list1))


def filter_range(a):
   new_list=[]
   for i in a:
       if i>=10 and i<=50:
           new_list.append(i)
   return new_list
list1=[10, 23, 323, 43, 5333]
print(filter_range(list1))

#exam questions#########
#1
list1=["a","b","c"]
list2=[1,2,3]
def func(list1,list2):
    result=""
    for i in range (len(list1)):
        result+=list1[i] + list2[i]
    return result
print(func(list1,list2))


#2
def factorial(n):
    result=1
    for i in range(2,n+1):
        result *= i
    return result
def isStrong(n):
    x=str(n)
    result=0
    for i in x:
        result +=factorial(int(i))
    if result==n:
        return True
    else:
        return False
print(isStrong(145))
"""
#3
passed = 0
failed = 0
count = 0
total = 0
score = int(input("Enter score: "))
while score != -1:
 if score >= 60:
  passed = passed + 1
else:
 failed = failed + 1
 total = total + score
 score = int(input("Enter score: "))

print("passed: ", passed)
print("failed: ", failed)
if count == 0:
 print("No score entered")
else:
 print("Average:", total / count)



