"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   数据预处理 - 读取并扩展数据到3600个点
*  @FileName:   pic1_preprocess.py
**************************************
"""

import csv
import os

def read_and_extend_data():
    """
    读取pic1_data.csv文件并扩展到3600个数据点
    保存到pic1_new文件夹
    """
    input_csv_path = '../pic/pic1/pic1_data.csv'
    output_csv_path = '../pic/pic1_new/pic1_data.csv'

    try:
        # 读取原始数据
        print(f"正在读取原始数据: {input_csv_path}")
        with open(input_csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return False

        # 跳过标题行，提取数据
        original_data = []
        for row in rows[1:]:
            if row and row[0].strip():  # 确保不是空行
                try:
                    value = float(row[0])
                    original_data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[0]}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(original_data)} 个原始数据点")

        # 扩展数据到3600个数据点（通过重复现有数据）
        target_length = 3600
        extended_data = []

        while len(extended_data) < target_length:
            remaining = target_length - len(extended_data)
            if remaining >= len(original_data):
                extended_data.extend(original_data)
            else:
                extended_data.extend(original_data[:remaining])

        print(f"扩展数据到 {len(extended_data)} 个数据点")
        print(f"扩展倍数: {len(extended_data) / len(original_data):.2f} 倍")

        # 保存扩展后的数据到新文件夹
        print(f"\n正在保存扩展后的数据到: {output_csv_path}")

        # 确保输出目录存在
        output_dir = '../pic/pic1_new'
        os.makedirs(output_dir, exist_ok=True)

        # 准备保存的数据
        data_to_save = []
        data_to_save.append(['序号', 'Current_Offset_NS'])  # 标题行

        # 写入数据行，第一列是序号，第二列是时间误差值
        for i, value in enumerate(extended_data, 1):
            data_to_save.append([i, value])

        # 写入CSV文件
        with open(output_csv_path, 'w', newline='', encoding='utf-8-sig') as file:
            writer = csv.writer(file)
            writer.writerows(data_to_save)

        print(f"[OK] 扩展数据已保存到: {output_csv_path}")
        print(f"  包含 {len(extended_data)} 个数据点")
        print(f"  数据格式: 序号, Current_Offset_NS")

        # 输出数据统计信息
        data_min = min(extended_data)
        data_max = max(extended_data)
        data_mean = sum(extended_data) / len(extended_data)

        print(f"\n数据统计:")
        print(f"  最小值: {data_min:.2f} NS")
        print(f"  最大值: {data_max:.2f} NS")
        print(f"  平均值: {data_mean:.2f} NS")
        print(f"  数据范围: {data_max - data_min:.2f} NS")

        return True

    except FileNotFoundError:
        print(f"错误：找不到文件 {input_csv_path}")
        return False
    except Exception as e:
        print(f"处理数据时发生错误：{e}")
        return False

def main():
    """
    主函数
    """
    print("=" * 60)
    print("Pic1 数据预处理程序")
    print("=" * 60)

    success = read_and_extend_data()

    if success:
        print("\n" + "=" * 60)
        print("[OK] 数据预处理完成！")
        print("  现在可以运行 pic1_new.py 进行绘图")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("[ERROR] 数据预处理失败！")
        print("=" * 60)

if __name__ == "__main__":
    main()
