current_step = 50
result = 0
range_len = 100
dir_vals = { 'L': -1, 'R': 1 }
with open('data_pro.txt') as f:
    for line in f:
        direction, steps = line[0], int(line[1:])
        for _ in range(steps):
            current_step = (current_step + dir_vals[direction]) % range_len
            if not current_step:
              result += 1

print(result)