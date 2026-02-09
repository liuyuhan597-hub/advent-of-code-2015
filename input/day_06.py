# Day 6: Probably a Fire Hazard
import os
import time


def solve_part1(instructions):
    """Part 1: 简单的开/关模式"""
    SIZE = 1000
    lights = [[False] * SIZE for _ in range(SIZE)]  # False=关, True=开

    for instruction in instructions:
        instruction = instruction.strip()
        if not instruction:
            continue

        words = instruction.split()

        if words[0] == "turn":
            action = words[1]  # "on" 或 "off"
            x1, y1 = map(int, words[2].split(','))
            x2, y2 = map(int, words[4].split(','))

            x1, x2 = sorted([x1, x2])
            y1, y2 = sorted([y1, y2])

            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    if action == "on":
                        lights[x][y] = True
                    else:  # "off"
                        lights[x][y] = False

        elif words[0] == "toggle":
            x1, y1 = map(int, words[1].split(','))
            x2, y2 = map(int, words[3].split(','))

            x1, x2 = sorted([x1, x2])
            y1, y2 = sorted([y1, y2])

            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    lights[x][y] = not lights[x][y]

    # 计算亮着的灯数量
    count = 0
    for row in lights:
        count += sum(1 for light in row if light)

    return count


def solve_part2(instructions):
    """Part 2: 亮度模式"""
    SIZE = 1000
    brightness = [[0] * SIZE for _ in range(SIZE)]  # 亮度值，初始为0

    for instruction in instructions:
        instruction = instruction.strip()
        if not instruction:
            continue

        words = instruction.split()

        if words[0] == "turn":
            action = words[1]  # "on" 或 "off"
            x1, y1 = map(int, words[2].split(','))
            x2, y2 = map(int, words[4].split(','))

            x1, x2 = sorted([x1, x2])
            y1, y2 = sorted([y1, y2])

            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    if action == "on":
                        brightness[x][y] += 1  # 亮度+1
                    else:  # "off"
                        brightness[x][y] = max(0, brightness[x][y] - 1)  # 亮度-1，最低为0

        elif words[0] == "toggle":
            x1, y1 = map(int, words[1].split(','))
            x2, y2 = map(int, words[3].split(','))

            x1, x2 = sorted([x1, x2])
            y1, y2 = sorted([y1, y2])

            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    brightness[x][y] += 2  # 亮度+2

    # 计算总亮度
    total_brightness = 0
    for row in brightness:
        total_brightness += sum(row)

    return total_brightness


def main():
    print("Day 6: Probably a Fire Hazard")
    print("=" * 50)

    # 自动检测文件位置
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # 尝试多个可能的路径
    possible_paths = [
        os.path.join(script_dir, 'input/day_06.txt'),
        os.path.join(script_dir, 'day_06.txt'),
        os.path.join(os.path.dirname(script_dir), 'input/day_06.txt'),
    ]

    instructions = None
    used_path = None

    for path in possible_paths:
        if os.path.exists(path):
            try:
                with open(path, 'r') as f:
                    instructions = f.readlines()
                used_path = path
                print(f"从 {path} 读取文件")
                break
            except Exception as e:
                print(f"读取 {path} 失败: {e}")

    if instructions is None:
        print("错误：找不到 input/day_06.txt 文件")
        return

    print(f"读取到 {len(instructions)} 条指令")

    # 验证 Part 1 答案（应该和网站上一致）
    print("\n--- Part 1 验证 ---")
    start_time = time.time()
    part1_result = solve_part1(instructions)
    part1_time = time.time() - start_time
    print(f"Part 1 结果: {part1_result} 盏灯亮着")
    print(f"你的网站答案: 400410")
    print(f"验证: {'✅ 一致' if part1_result == 400410 else '❌ 不一致'}")
    print(f"用时: {part1_time:.2f} 秒")

    # 计算 Part 2
    print("\n--- Part 2 计算 ---")
    start_time = time.time()
    part2_result = solve_part2(instructions)
    part2_time = time.time() - start_time

    print(f"Part 2 答案: 总亮度 = {part2_result}")
    print(f"用时: {part2_time:.2f} 秒")

    # 测试例子
    print("\n--- 测试例子 ---")

    # 例子1: turn on 0,0 through 0,0
    test1 = ["turn on 0,0 through 0,0"]
    print(f"测试 'turn on 0,0 through 0,0': {solve_part2(test1)} (应为 1)")

    # 例子2: toggle 0,0 through 999,999
    test2 = ["toggle 0,0 through 999,999"]
    print(f"测试 'toggle 0,0 through 999,999': {solve_part2(test2)} (应为 2,000,000)")

    print("\n" + "=" * 50)
    print(f"最终 Part 2 答案: {part2_result}")
    print("请将这个数字填入网站提交")
    print("=" * 50)

    return part2_result


if __name__ == "__main__":
    main()