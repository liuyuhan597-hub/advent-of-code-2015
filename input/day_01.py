# Day 1: Not Quite Lisp
import os

# 获取当前文件所在目录
current_dir = os.path.dirname(os.path.abspath(__file__))

# 构建正确的文件路径
input_file = os.path.join(current_dir, 'day_01.txt')

# 读取输入文件
with open(input_file, 'r') as f:
    instructions = f.read().strip()

print(f"读取到 {len(instructions)} 个字符")

# ===== Part 1 =====
floor = 0
for char in instructions:
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1

print(f"Part 1 答案: {floor}")

# ===== Part 2 =====
floor = 0
basement_pos = None

for position, char in enumerate(instructions, start=1):
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1

    if floor == -1 and basement_pos is None:
        basement_pos = position

if basement_pos:
    print(f"Part 2 答案: {basement_pos}")
else:
    print("Part 2 答案: 从未进入地下室")
