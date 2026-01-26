"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   数据预处理 - 计算并保存jitter数据
*  @FileName:   pic8_preprocess.py
**************************************
"""

import csv
import os

def read_csv_data():
    """
    读取delay.csv文件中的时延数据
    返回时延数据列表
    """
    csv_path = '../pic8/delay.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return []

        # 跳过标题行，提取delay数据（单列或第一列）
        delay_data = []
        for row in rows[1:]:
            if row:
                # 尝试读取第一列或唯一列
                value_str = row[0] if len(row) >= 1 else row[0]
                if value_str.strip():
                    try:
                        value = float(value_str)
                        delay_data.append(value)
                    except ValueError:
                        print(f"警告：无法转换数据 '{value_str}' 为数字，跳过")
                        continue

        print(f"成功读取 {len(delay_data)} 个时延数据点")
        return delay_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return []

def calculate_jitter1(delay_data):
    """
    计算jitter1（后一个数据减前一个数据，第一个数据减平均值）
    jitter1[0] = delay[0] - mean_delay
    jitter1[i] = delay[i] - delay[i-1] for i > 0
    """
    if not delay_data:
        print("错误：没有时延数据")
        return []

    # 计算平均值
    mean_delay = sum(delay_data) / len(delay_data)
    jitter1 = []

    # 第一个数据点：减去平均值
    jitter1.append(delay_data[0] - mean_delay)

    # 其他数据点：后一个数据减前一个数据
    for i in range(1, len(delay_data)):
        jitter_value = delay_data[i] - delay_data[i-1]
        jitter1.append(jitter_value)

    print(f"成功计算 {len(jitter1)} 个jitter1数据点")
    print(f"平均值: {mean_delay:.3f} μs")
    return jitter1

def calculate_jitter2(delay_data):
    """
    计算jitter2（每个数据减去最小值）
    jitter2[i] = delay[i] - min_delay
    """
    if not delay_data:
        print("错误：没有时延数据")
        return []

    min_delay = min(delay_data)
    jitter2 = [delay - min_delay for delay in delay_data]

    print(f"成功计算 {len(jitter2)} 个jitter2数据点")
    print(f"最小时延: {min_delay:.3f} μs")
    return jitter2

def calculate_jitter3(delay_data):
    """
    计算jitter3（当前数值减去平均值）
    jitter3[i] = delay[i] - mean_delay
    """
    if not delay_data:
        print("错误：没有时延数据")
        return []

    mean_delay = sum(delay_data) / len(delay_data)
    jitter3 = [delay - mean_delay for delay in delay_data]

    print(f"成功计算 {len(jitter3)} 个jitter3数据点")
    print(f"平均值: {mean_delay:.3f} μs")
    return jitter3

def save_jitter_data(jitter1, jitter2, jitter3):
    """
    保存jitter1、jitter2和jitter3数据到CSV文件，保留原始精度
    """
    try:
        output_dir = ''
        os.makedirs(output_dir, exist_ok=True)

        # 保存jitter1数据
        jitter1_path = os.path.join(output_dir, 'jitter1.csv')
        with open(jitter1_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['序号', 'jitter1_us'])  # 标题行
            for i, jitter in enumerate(jitter1, 1):
                writer.writerow([i, jitter])  # 保留原始精度

        # 保存jitter2数据
        jitter2_path = os.path.join(output_dir, 'jitter2.csv')
        with open(jitter2_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['序号', 'jitter2_us'])  # 标题行
            for i, jitter in enumerate(jitter2, 1):
                writer.writerow([i, jitter])  # 保留原始精度

        # 保存jitter3数据
        jitter3_path = os.path.join(output_dir, 'jitter3.csv')
        with open(jitter3_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['序号', 'jitter3_us'])  # 标题行
            for i, jitter in enumerate(jitter3, 1):
                writer.writerow([i, jitter])  # 保留原始精度

        print(f"\n[OK] jitter1数据已保存到: {jitter1_path}")
        print(f"[OK] jitter2数据已保存到: {jitter2_path}")
        print(f"[OK] jitter3数据已保存到: {jitter3_path}")
        return True

    except Exception as e:
        print(f"保存jitter数据时发生错误：{e}")
        return False

def main():
    """
    主函数
    """
    print("=" * 60)
    print("Pic8 数据预处理程序")
    print("=" * 60)

    # 读取时延数据
    print("\n=== 读取时延数据 ===")
    delay_data = read_csv_data()

    if not delay_data:
        print("\n[ERROR] 数据预处理失败！")
        return

    # 限制前1000个数据点
    delay_data = delay_data[:1000]
    print(f"使用前 {len(delay_data)} 个数据点")

    # 计算jitter1、jitter2和jitter3
    print("\n=== 计算jitter数据 ===")
    jitter1 = calculate_jitter1(delay_data)
    jitter2 = calculate_jitter2(delay_data)
    jitter3 = calculate_jitter3(delay_data)

    # 保存jitter数据
    print("\n=== 保存jitter数据 ===")
    success = save_jitter_data(jitter1, jitter2, jitter3)

    if success:
        print("\n" + "=" * 60)
        print("[OK] 数据预处理完成！")
        print("  现在可以运行以下绘图程序:")
        print("  - pic8_new_jitter1.py  (jitter1时序图)")
        print("  - pic8_new_jitter2.py  (jitter2时序图)")
        print("  - pic8_new_jitter3.py  (jitter3时序图)")
        print("  - pic8_new_pdf.py      (jitter1概率分布图)")
        print("=" * 60)
    else:
        print("\n[ERROR] 数据预处理失败！")

if __name__ == "__main__":
    main()
