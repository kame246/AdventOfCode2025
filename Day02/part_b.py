ranges = []

def is_valid(num):
    snum = str(num)
    for step in range(1, len(snum) // 2 + 1):
        start = 0
        end = len(snum)
        s = set()
        while start < end:
            s.add(snum[start:start+step])
            start += step
        if len(s) == 1:
            return False
    return True

result = 0
with open('data_pro.txt') as f:
    for line in f:
        line_ranges = line.rstrip().split(',')
        for line_range in line_ranges:
            if line_range:
                a, b = line_range.split('-')
                for number in range(int(a), int(b)+1):
                    if not is_valid(number):
                        result += number

print(result) # 17298174201