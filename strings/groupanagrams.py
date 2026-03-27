from collections import defaultdict

def group_anagrams(strs):
    hashmap = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        hashmap[key].append(s)
    return list(hashmap.values())
strs = input().split()
print(group_anagrams(strs))    