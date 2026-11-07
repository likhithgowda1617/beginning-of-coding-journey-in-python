#sets are mutable, unordered collections of unique elements. They are defined using curly braces {} or the set() constructor.
#elements of set are immutable, meaning they cannot be changed after creation. However, the set itself can be modified by adding or removing elements.

#“uncomment one block at a time to run it”
# set1=set()
# set1.add(1)
# set1.add(2)
# set1.add(3)
# set1.add(3) #duplicate element will not be added
# set1.add((1,3,2))#this will work because tuples are immutable and can be added to a set
#set1.add([1,2,3]) #this will not work because lists are mutable and cannot be added to a 
 # print(set1)
# print(set1.pop()) #removes and returns an arbitrary element from the 
# set2={3,5,5,6}
# print(set1.union(set2)) #returns a new set with all unique elements from both sets
# print(set1.intersection(set2)) #returns a new set with elements that are common to both sets
