# while loop

s=input("Enter the string:")
i=0
while i<len(s):
    if s[i]!=" ":
        print(s[i])
    i+=1



# Names
name=['Anamika','fathimafida','Mubashira','Shamas','Abrar','anu']
i=0
while i<len(name):
    if len(name[i])>4:
        print(name[i])
    i+=1



# Numbers of uppercase
s=input("Enter the string:")
count=0
i=0
while i<len(s):
    if s[i].isupper():
        count += 1
    i += 1
print("Uppercase letters:",count)



# length of list
list=['apple','banana','cherry']
i=0
while i<len(list):
    print(list[i],"=",len(list[i]))
    i+=1



# count of vowels
s=input("Enter your string:")
count=0
i=0
while i<len(s):
    if s[i] in 'aeiouAEIOU':
        count+=1
    i+=1
print("count of vowels=",count)






# Functions

# remove duplicates
def remove_duplicates(l):
    new=[]
    for i in l:
        if i not in new:
            new.append(i)
    return new

list=['apple','banana','apple','orange']
print(remove_duplicates(list))



# number of words in sentance
def count_words(sentance):
    words=sentance.split()
    return len(words)
s=input("Enter a sentance:")
print("Word:",count_words(s))


# palindrome
def palindrome(s):
    rev=""
    for i in s:
        rev =i+rev
    if s==rev:
        return True
    else:
        return False
string=input("Enter your String:")
print(palindrome(string))


# sum of list
def find_sum(l):
    total=0
    for i in l:
        total=total+i
    return total

numbers=[10,5,20,40]
print("sum=",find_sum(numbers))


# average 3 numbers
def average(a,b,c):
    avg=(a+b+c)/3
    return avg

x=int(input("Enter the First Number:"))
y=int(input("Enter the second number:"))
z=int(input("Enter the Third Number:"))
print("Average=",average(x,y,z))


# even numbers
def even_numbers(l):
    even=[]
    for i in l:
        if i % 2==0:
            even.append(i)
    return even

numbers=[1,2,3,4,5,6,7,8]
print(even_numbers(numbers))


# count og digit
def count_digit(number):
    count=0
    while number>0:
        count += 1
        number=number//10
    return count

num=int(input("Enter a number:"))
print("Number of digit=",count_digit(num))



# sum of even numbers
def sum_even(num):
    sum=0
    while num > 0:
        digit=num%10
        if digit % 2 == 0:
            sum+=digit
        num //=10
    return sum

n=int(input("Enter a number:"))
print("sum of even numbers=",sum_even(n))


