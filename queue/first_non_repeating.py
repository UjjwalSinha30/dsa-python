from collections import deque

def first_non_repeating(stream):
    freq = {}
    result = []
    q = deque()
    for ch in stream:
        freq[ch] = freq.get(ch, 0) + 1
        q.append(ch)
        while q and freq[q[0]] > 1:
            q.popleft()
        if q:
            result.append(q[0])
        else:
            result.append(-2)        


stream = "aabc"
print(first_non_repeating(stream))    