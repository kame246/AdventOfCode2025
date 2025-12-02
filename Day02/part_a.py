def is_valid(num):
    snum = str(num)
    div = len(snum) // 2
    return not snum[:div] == snum[div:]

result = 0
with open('data_pro.txt') as f:
    for line in f:
        for line_range in line.rstrip().split(','):
            if line_range:
                a, b = line_range.split('-')
                for number in range(int(a), int(b)+1):
                    if not is_valid(number):
                        result += number

print(result) # 12586854255