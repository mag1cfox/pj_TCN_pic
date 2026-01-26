"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   数据预处理 - 读取ADEV.csv并保存预处理数据
*  @FileName:   pic2_preprocess.py
**************************************
"""

import csv
import os
import numpy as np

def read_and_preprocess_data():
    """
    读取ADEV.csv文件中的Allan Deviation数据
    进行预处理并保存到pic2_new文件夹
    """
    input_csv_path = '../pic2/ADEV.csv'
    output_csv_path = 'pic2_data.csv'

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
        taus = []
        adevs = []

        for row in rows[1:]:
            if row and len(row) >= 3:  # 确保至少有3列数据
                try:
                    tau = float(row[0])
                    adev = float(row[2])  # 第3列是Allan_Deviation
                    taus.append(tau)
                    adevs.append(adev)
                except ValueError:
                    print(f"警告：无法转换数据 '{row}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(taus)} 个Allan Deviation数据点")

        # 保存预处理数据到新文件夹
        print(f"\n正在保存预处理数据到: {output_csv_path}")

        # 确保输出目录存在
        output_dir = ''
        os.makedirs(output_dir, exist_ok=True)

        # 准备保存的数据 - 只保存绘图需要的两列
        data_to_save = []
        data_to_save.append(['Tau(s)', 'ADEV(s)'])  # 简化的标题行

        for tau, adev in zip(taus, adevs):
            data_to_save.append([tau, adev])

        # 写入CSV文件
        with open(output_csv_path, 'w', newline='', encoding='utf-8-sig') as file:
            writer = csv.writer(file)
            writer.writerows(data_to_save)

        print(f"[OK] 预处理数据已保存到: {output_csv_path}")
        print(f"  包含 {len(taus)} 个数据点")
        print(f"  数据格式: Tau(s), ADEV(s)")

        # 输出数据统计信息
        print(f"\n数据统计:")
        print(f"  Tau范围: {min(taus)} 到 {max(taus)}")
        print(f"  ADEV范围: {min(adevs):.2e} 到 {max(adevs):.2e}")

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
    print("Pic2 数据预处理程序")
    print("=" * 60)

    success = read_and_preprocess_data()

    if success:
        print("\n" + "=" * 60)
        print("[OK] 数据预处理完成！")
        print("  现在可以运行 pic2_new.py 进行绘图")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("[ERROR] 数据预处理失败！")
        print("=" * 60)

if __name__ == "__main__":
    main()
