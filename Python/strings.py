# a="arora"
# if a==a[-1::-1]:
#     print("palindrome")
# else:
#     print("not a palindrome")


# a="     MADAM       "
# print(a.lstrip(),"h")
# print(a.rstrip(),"h")


# a="the times of india"
# l=a.split("i")
# print(l)


# a="abhinav"
# print(a.upper())  #uppercase the whole string
# print(a.lower())  #lower the whole string
# print(a.capitalize())   #only capitalise the first letter
# print(a.title())     #first letter of every word capital


#BOOLEAN METHODS :

# a="abhinav"
# print(a.startswith(a))
# print(a.endswith())
# print(a.isalnum())
# print(a.isalpha())
# print(a.isdigit())

# a="i am the one"
# b=a.split()
# print(len(b))    #to count no. of words

# a="abhinav"
# count=0
# for x in a:
#     if x in "aeiouAEIOU":
#         count+=1
# print(count)     #to count no of vowels

# a="abhinav"
# count=0
# for i in a:
#     if i.isupper():
#         count+=1
# print(count)

# a="abhinav"
# count=0
# for i in a:
#     if i.islower():
#         count+=1
# print(count)


# DICTIONARY 

# d={1:"abhinav",2:"singh",3:"python"}
# # print(len(d))   #to count no. of items in dictionary

# # d[key]=value   #to add items in dictionary with corresponding key and value

# print(d.keys())    #list of all keys in dictionary
# print(d.values())  #list of all values in dictionary
# print(d.items())  #provide tuple of key and value pair
# print(d.get(1))   #to get value of key 1

# for key,value in d.items():
#     print(key,value)   #to print key and value pair in dictionary

# a="mississippie"
# d={}
# for i in a:
#     if i in d.keys():
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)   #to count the frequency of each character in string

# NESTED DICTIONARY

# d={1:{"name":"abhinav","age":20},2:{"name":"singh","age":25}}
# print(d[1])
# print(d[1]["name"])   #to access the value of name in nested dictionary

#dictionary comprehension
# li=[1,2,3,4,5,6,7]
# square={x:x**2 for x in li if x%2==0}   #to create a dictionary with key as number and value as square of that
# print(square)   #to create a dictionary with key as number and value as square of that

# a="odd"
# b="even"
# l=[1,2,3,4,5,6,7]
# d={}
# for i in l:
#     if i%2==0:
#         d[i]=b
#     else:
#         d[i]=a
# print(d)   #to create a dictionary with key as number and value as odd or even


# l=[1,2,3,4,5,6,7,8,9,10]
# # dic={x:("even" if x%2==0 else "odd") for x in l}   #to create a dictionary with key as number and value as odd or even
# # print(dic)

# d={x:x+10 for x in l}   #to create a dictionary with key as number and value as number+10
# print(d)

# dic={x:("true" if x%3==0 else "false") for x in range(10,32)}
# print(dic)

#SET
# a={10,20,30,40,50,50,50,60}

# a.pop()   #randomly remove the element from set
# print(a)

# a.remove(20)   #to remove the element from set
# a.discard(30)   #to remove the element from set
# a.add(70)   #to add the element in set

# a={10,20,30,40,50}
# b={30,40,50,60,70}
# c=a&b   #intersection of two sets #a.intersection(b)   #to get the intersection of two sets
# d=a|b   #union of two sets #a.union(b)   #to get the union of two sets
# e=a-b   #difference of two sets #a.difference(b)   #to get the difference of two sets
# a.intersection_update(b)   #to update the set a with intersection of a and b
# print(c)
# print(d)
# print(e)

