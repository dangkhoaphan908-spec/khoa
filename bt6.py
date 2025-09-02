# 1. Sum all items in a list
def sum_list(lst):
    return sum(lst)

# 2. Multiply all items in a list
def multiply_list(lst):
    result = 1
    for x in lst:
        result *= x
    return result

# 3. Largest number from a list
def max_list(lst):
    return max(lst)

# 4. Smallest number from a list
def min_list(lst):
    return min(lst)

# 5. Count strings with first=last char and length >=2
def count_strings(lst):
    return sum(1 for s in lst if len(s) >= 2 and s[0] == s[-1])

# 6. Sort by last element of tuple
def sort_last(lst):
    return sorted(lst, key=lambda x: x[-1])

# 7. Remove duplicates from list
def remove_duplicates(lst):
    return list(set(lst))

# 8. Check if list is empty
def is_empty(lst):
    return len(lst) == 0

# 9. Clone list
def clone_list(lst):
    return lst[:]

# 10. Words longer than n
def words_longer_than_n(words, n):
    return [w for w in words if len(w) > n]

# 11. Check common member
def has_common_member(a, b):
    return bool(set(a) & set(b))

# 12. Remove 0th, 4th, 5th elements
def remove_elements(lst):
    return [x for i, x in enumerate(lst) if i not in (0,4,5)]

# 13. 3*4*6 3D array of '*'
def gen_array():
    return [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]

# 14. Remove even numbers
def remove_even(lst):
    return [x for x in lst if x % 2 != 0]

# 15. Shuffle list
import random
def shuffle_list(lst):
    random.shuffle(lst)
    return lst

# 16. First and last 5 square numbers
def square_list():
    squares = [x**2 for x in range(1, 31)]
    return squares[:5] + squares[-5:]

# 17. Check if all numbers are prime
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

def all_primes(lst):
    return all(is_prime(x) for x in lst)

# 18. All permutations of list
from itertools import permutations
def all_perms(lst):
    return list(permutations(lst))

# 19. Difference between two lists
def list_diff(a, b):
    return list(set(a) - set(b)) + list(set(b) - set(a))

# 20. Access index of list
def index_access(lst):
    return [(i, v) for i, v in enumerate(lst)]

# 21. Convert chars list to string
def chars_to_string(lst):
    return ''.join(lst)

# 22. Index of item
def find_index(lst, item):
    return lst.index(item)

# 23. Flatten a shallow list
import itertools
def flatten(lst):
    return list(itertools.chain.from_iterable(lst))

# 24. Append list to another
def append_list(a, b):
    return a + b

# 25. Random choice
def random_choice(lst):
    return random.choice(lst)

# 26. Circularly identical
def circularly_identical(a, b):
    return len(a) == len(b) and ''.join(map(str,a)) in ''.join(map(str,b*2))

# 27. Second smallest
def second_smallest(lst):
    return sorted(set(lst))[1]

# 28. Second largest
def second_largest(lst):
    return sorted(set(lst))[-2]

# 29. Unique values
def unique_values(lst):
    return list(set(lst))

# 30. Frequency of elements
from collections import Counter
def freq_elements(lst):
    return dict(Counter(lst))

# 31. Count elements in range
def count_in_range(lst, min_val, max_val):
    return sum(min_val <= x <= max_val for x in lst)

# 32. Check if sublist in list
def contains_sublist(lst, sub):
    return any(lst[i:i+len(sub)] == sub for i in range(len(lst)-len(sub)+1))

# 33. All sublists
def all_sublists(lst):
    return [lst[i:j] for i in range(len(lst)) for j in range(i+1, len(lst)+1)]

# 34. Sieve of Eratosthenes
def sieve(n):
    primes = [True]*(n+1)
    primes[0]=primes[1]=False
    for i in range(2,int(n**0.5)+1):
        if primes[i]:
            for j in range(i*i,n+1,i):
                primes[j]=False
    return [i for i,v in enumerate(primes) if v]

# 35. Concatenate with range
def concat_range(lst, n):
    return [x+str(i) for i in range(1,n+1) for x in lst]

# 36. Variable id
def var_id(x):
    return id(x)

# 37. Common items in two lists
def common_items(a, b):
    return list(set(a) & set(b))

# 38. Swap nth and (n+1)th
def swap_pairs(lst):
    return [lst[i^1] if i+1 < len(lst) else lst[i] for i in range(len(lst))]

# 39. Convert list of ints to single int
def list_to_int(lst):
    return int(''.join(map(str,lst)))

# 40. Split list by first char
from collections import defaultdict
def split_by_first_char(words):
    d=defaultdict(list)
    for w in words:
        d[w[0]].append(w)
    return dict(d)

# 41. Create multiple lists
def multiple_lists(n):
    return [[] for _ in range(n)]

# 42. Missing and additional values
def missing_additional(a, b):
    return {"missing": list(set(a)-set(b)), "additional": list(set(b)-set(a))}

# 43. Split list into variables
def split_into_vars(lst):
    return tuple(lst)

# 44. Groups of 5 consecutive numbers
def group_five(lst):
    return [lst[i:i+5] for i in range(0,len(lst),5)]

# 45. Pair to sorted unique array
def pair_to_sorted_unique(a, b):
    return sorted(set(a+b))

# 46. Odd items from list
def odd_items(lst):
    return lst[1::2]

# 47. Insert element before each element
def insert_before(lst, elem):
    result=[]
    for x in lst:
        result.append(elem)
        result.append(x)
    return result

# 48. Print nested lists
def print_nested(lst):
    for sub in lst:
        print(sub)

# 49. List to list of dicts
def list_to_dicts(names, codes):
    return [{"color_name": n, "color_code": c} for n,c in zip(names,codes)]

# 50. Sort list of nested dicts
def sort_nested_dicts(lst, key):
    return sorted(lst, key=lambda x: x[key])