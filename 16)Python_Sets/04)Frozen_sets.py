"""Frozen Set is an immuteable version of a set
Unlike Sets elements cannot be added or remvoed from a Set.
Like Sets it contains unique, unordered and unchangeable elements.
"""
# Creating a frozenset
# Use the frozenset()

frozen_Set = ({1,2,3})
froze = frozen_Set.copy()
print(froze)

# Create the set
colors = {"red", "green", "blue"}
# Print the set
print(colors)
# Add "yellow"
colors.add("yellow")
# Remove "green"
colors.discard("green")
# Print the number of items
print(len(colors))
