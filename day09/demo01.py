
# universal set -- finite set of values so that given sets will be subset of that set.
#   it can be used to find complement of that set.

universal_set = set(range(10))
print("universal_set =", universal_set) # {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

set1 = {1, 3, 5, 7}
print("set1 =", set1) # {1, 3, 5, 7}

# find the elements which are not in set1 (w.r.t. universal_set)
set2 = universal_set - set1
print("set2 (complement of set1) =", set2) # {0, 2, 4, 6, 8, 9
