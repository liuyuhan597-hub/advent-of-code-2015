# Day 3: Perfectly Spherical Houses in a Vacuum

def part1(instructions):
    """Santa 一个人移动"""
    x, y = 0, 0
    visited = {(0, 0)}

    for move in instructions:
        if move == '^':
            y += 1
        elif move == 'v':
            y -= 1
        elif move == '>':
            x += 1
        elif move == '<':
            x -= 1

        visited.add((x, y))

    return len(visited)


def part2(instructions):
    """Santa 和 Robo-Santa 交替移动"""
    # Santa 的位置
    sx, sy = 0, 0
    # Robo-Santa 的位置
    rx, ry = 0, 0

    visited = {(0, 0)}  # 两人都从起点开始

    for i, move in enumerate(instructions):
        if i % 2 == 0:  # 偶数索引：Santa 移动
            if move == '^':
                sy += 1
            elif move == 'v':
                sy -= 1
            elif move == '>':
                sx += 1
            elif move == '<':
                sx -= 1
            visited.add((sx, sy))
        else:  # 奇数索引：Robo-Santa 移动
            if move == '^':
                ry += 1
            elif move == 'v':
                ry -= 1
            elif move == '>':
                rx += 1
            elif move == '<':
                rx -= 1
            visited.add((rx, ry))

    return len(visited)


def main():
    # 注意：根据你的文件位置修改路径
    # 如果 .py 和 .txt 在同一个文件夹，用 'day_03.txt'
    # 如果在正确结构，用 'input/day_03.txt'
    with open('day_03.txt', 'r') as f:  # 根据你的情况修改
        instructions = f.read().strip()

    print(f"读取到 {len(instructions)} 个移动指令")

    # Part 1
    result1 = part1(instructions)
    print(f"Part 1 答案: {result1} 间房子（Santa 一个人）")

    # Part 2
    result2 = part2(instructions)
    print(f"Part 2 答案: {result2} 间房子（Santa + Robo-Santa）")

    return result1, result2


# 测试函数
def test():
    print("=== 测试例子 ===")

    # Part 1 测试
    tests1 = [
        (">", 2),
        ("^>v<", 4),
        ("^v^v^v^v^v", 2),
    ]

    print("Part 1 测试:")
    for instr, expected in tests1:
        result = part1(instr)
        status = "✓" if result == expected else "✗"
        print(f"  '{instr}' -> {result} {status} (期望: {expected})")

    # Part 2 测试
    tests2 = [
        ("^v", 3),
        ("^>v<", 3),
        ("^v^v^v^v^v", 11),
    ]

    print("\nPart 2 测试:")
    for instr, expected in tests2:
        result = part2(instr)
        status = "✓" if result == expected else "✗"
        print(f"  '{instr}' -> {result} {status} (期望: {expected})")


if __name__ == "__main__":
    # 先运行测试确保逻辑正确
    test()
    print("\n" + "=" * 50 + "\n")

    # 运行真实数据
    main()