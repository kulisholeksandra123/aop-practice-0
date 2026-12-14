lengths = [10, 15, 20]
k = 5

left = 1
right = max(lengths)
answer = 0

while left <= right:
    mid = (left + right) // 2

    pieces = 0
    for length in lengths:
        pieces += length // mid

    if pieces >= k:
        answer = mid
        left = mid + 1
    else:
        right = mid - 1

print(answer)