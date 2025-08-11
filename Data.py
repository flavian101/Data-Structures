my_list = [] #new list

#append elements to List
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insert 15 at second position in the list
my_list.insert(1, 15)

#extend m_list with another List
my_list.extend([50, 60, 70])

#remove last element from the list
my_list.pop()

#sort list in ascending order
my_list.sort()

index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)