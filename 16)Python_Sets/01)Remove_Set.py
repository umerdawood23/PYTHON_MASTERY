"""Remove Set Items"""
# Using the Remove Method to remvoe the Item
thisset = {"XAUUSD", "GBPUSD", "OIL", "EURUSD", "GBPJPY"}
thisset.remove("GBPUSD") 
print(thisset)

# Using the .discard() Method to remove the item
# Will not raise error if the item not pressent
thisset.discard("XAUUSD")
print(thisset)


# Using the pop() method to remove an item
x = thisset.pop()
print(x)
print(thisset)

# Using the Clear Method to Clear the Set
# Does not deletes the Set
thisset.clear()
print(thisset)


# Del Method
del thisset


