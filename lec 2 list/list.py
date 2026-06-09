my_list = [1, 2, 3]

# __add__
print(my_list.__add__([4, 5]))

# __contains__
print(my_list.__contains__(2))

# __getitem__
print(my_list.__getitem__(0))

# __setitem__
my_list.__setitem__(0, 100)
print(my_list)

# __delitem__
temp = [1, 2, 3]
temp.__delitem__(1)
print(temp)

# __len__
print(my_list.__len__())

# __iter__
for item in my_list.__iter__():
    print(item)

# __reversed__
for item in reversed(my_list):
    print(item)

# __mul__
print(my_list.__mul__(2))

# __rmul__
print(my_list.__rmul__(2))

# __iadd__
my_list.__iadd__([4, 5])
print(my_list)

# __imul__
my_list.__imul__(2)
print(my_list)

# __eq__
print(my_list.__eq__(my_list))

# __ne__
print(my_list.__ne__([1, 2, 3]))

# __gt__
print([3, 4].__gt__([1, 2]))

# __lt__
print([1, 2].__lt__([3, 4]))

# __ge__
print([1, 2].__ge__([1, 2]))

# __le__
print([1, 2].__le__([1, 2]))

# __repr__
print(my_list.__repr__())

# __str__
print(my_list.__str__())

# __sizeof__
print(my_list.__sizeof__())

# __class__
print(my_list.__class__)

# __doc__
print(list.__doc__)

# Normal list methods
nums = [1, 2, 3]

nums.append(4)
print(nums)

nums.extend([5, 6])
print(nums)

nums.insert(1, 100)
print(nums)

print(nums.index(100))

print(nums.count(2))

copy_nums = nums.copy()
print(copy_nums)

nums.remove(100)
print(nums)

print(nums.pop())
print(nums)

nums.reverse()
print(nums)

nums.sort()
print(nums)

nums.clear()
print(nums)