dic = {
    "Name" : "Jeswin",
    "Age" : 21,
    "Height" : 6.1
}

print(dic["Name"])
#updating and adding
dic["Weight"] = 75
dic["Age"] = 21
print(dic)

#accessin elements in a dictionary
print(dic.values())
print(dic.keys())
print(dic.items())
print(dic.get("Weight"))

#using loops
for key in dic:
    print(key)
for values in dic.values():
    print(values)
for key, val in dic.items():
    print(key, val)

#removing
print(dic.pop("Height"))
del dic["Age"]
print(dic)


#frequency of a given array
arr = [9,2,8,3,6,8,8,2,5,6]
freq = {}

for i in arr:
    freq[i] = freq.get(i,0) + 1

print(freq)



#maximum frequency of a key
arr = [9,2,8,3,6,8,8,2,5,6]
freq = {}

for i in arr:
    freq[i] = freq.get(i,0) + 1

max_val = 0
max_count = 0

for key,val in freq.items():
    if(val > max_count):
        max_val = key
        max_count = val

print(max_val, max_count)



#checks if a key exists
dic = {
    "a" : "Apple",
    "b" : "Banana",
    "c" : "Carrot"
}
key = 'b'

if(key in dic):
    print("Yes")
else:
    print("No")



#summing the values in the dictionary
dic = {
    "a" : 10,
    "b" : 20,
    "c" : 30
}
sums = 0
for val in dic.values():
    sums += val

print(sums)



#frequency of a character
string = "malayalam"
freq = {}
for ch in string:
    freq[ch] = freq.get(ch,0) + 1
print(freq)



#Hashing Concept (Core DSA Idea)
arr = [5,3,2,1,6,8]
hash_map = {}
target = 6

for i in arr:
    hash_map[i] = 1

if(target in hash_map):
    print("Present")
else:
    print("Not present")


#find the unique elements
arr = [1,1,2,2,3,4,4,5,5]
freq = {}

for i in arr:
    freq[i] = freq.get(i,0) + 1

for num in arr:
    if(freq[num] == 1):
        print(num)
        break


#sorting a dictionary
#Sort Dictionary by Keys (Ascending)
dic = {"c" : 3, "a" : 1, "b" : 2}
dic_sort = dict(sorted(dic.items()))
print(dic_sort)

#Sort Dictionary by Keys (Descending)
dic = {"c" : 3, "a" : 1, "b" : 2}
dic = dict(sorted(dic.items(),reverse = True))
print(dic)



#Sort Dictionary by Values (Ascending)
dic = {"a": 3, "b": 1, "c": 2}
dic_sorted = dict(sorted(dic.items(), key = lambda x:x[1]))
print(dic_sorted)

#Sort Dictionary by Values (Descending)
dic = {"a": 3, "b": 1, "c": 2}
dic_sorted = dict(sorted(dic.items(), key = lambda x:x[1],reverse = True))
print(dic_sorted)
