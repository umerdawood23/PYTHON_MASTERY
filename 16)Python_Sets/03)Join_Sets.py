Set_1 = {1,2,3,4}
Set_2 = {5,6,7,8}

"""set_3 = Set_1.union(Set_2)
print(set_3)

set_3 = Set_1 | Set_2
print(set_3)
The update() method inserts new items from one set into another set
It does not create a new but updates the original setSet_1.update(Set_2)
print(Set_1)
"""

#Only Keeps the duplicates
#The insersection() method returns a new set while only containing the new set"""

#set_4 = Set_1.intersection(Set_2)
#print(set_4)

Set_1.intersection_update(Set_2)
print(Set_1)
Set_3 = Set_1.difference(Set_2)
print(Set_3)