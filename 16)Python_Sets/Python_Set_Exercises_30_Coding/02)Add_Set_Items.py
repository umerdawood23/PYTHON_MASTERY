"""Once set is created, you cannot change its items, but you can add new items to it,
using the .add method"""

thisset = {"A", "B", "C"}
thisset.add("D")
print(thisset)

thisset_1 = {"E,","F"}
thisset.update(thisset_1)
print(thisset)

this_list = ["Apple", "Banana"]
thisset.update(this_list)
print(thisset)