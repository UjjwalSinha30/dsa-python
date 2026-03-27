def longest_substr_without_rep(s):
    l = 0
    max_len=0
    charset = set()
    
    for r in range(len(s)):
        while s[r] in charset:
            charset.remove(s[l])
            l += 1
        charset.add(s[r])
        max_len=max(max_len, r-l+1)
    return max_len
s = input()
print(longest_substr_without_rep(s))        

        
