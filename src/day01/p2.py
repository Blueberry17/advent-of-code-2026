data = open("input.txt").read().split()

freq = dict()
for i in map(int, data):
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

freq = {k: v for k, v in sorted(freq.items(), key=lambda item: item[1])}
nums = list(freq.keys())
print(nums[0] * nums[1] * nums[2])
