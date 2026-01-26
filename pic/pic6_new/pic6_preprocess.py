"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   数据预处理 - 计算Allan方差并保存
*  @FileName:   pic6_preprocess.py
**************************************
"""

import csv
import os
import numpy as np

def read_csv_data():
    """
    读取pic5_data.csv文件中的时间误差数据
    返回数据列表
    """
    csv_path = '../pic6/pic5_data.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return []

        # 跳过标题行，提取第一列数据
        data = []
        for row in rows[1:]:
            if row and row[0].strip():  # 确保第一列不为空
                try:
                    value = float(row[0])
                    data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[0]}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(data)} 个原始数据点")
        return data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return []

def calculate_allan_variance(data, taus, sample_rate=1.0):
    """
    计算艾伦方差(Allan Variance)

    参数：
    data: 时间序列数据（纳秒单位）
    taus: 平均时间数组（采样点数）
    sample_rate: 采样率（Hz），默认1Hz

    返回：
    allan_variances: 艾伦方差（Allan Variance，AVAR）
    """
    if len(data) == 0:
        return np.array([])

    # 将纳秒转换为秒
    data_array = np.array(data) * 1e-9  # ns -> s
    allan_variances = []

    for tau in taus:
        if tau <= 0:
            allan_variances.append(np.nan)
            continue

        # 确保有足够的簇进行双样本方差计算
        max_clusters = len(data_array) // tau
        if max_clusters < 2:
            allan_variances.append(np.nan)
            continue

        # 创建簇 - 使用前 max_clusters * tau 个数据点
        usable_data = data_array[:max_clusters * tau]
        clusters = usable_data.reshape(max_clusters, tau)

        # 计算每个簇的平均值（时间平均）
        cluster_means = np.mean(clusters, axis=1)

        # Allan方差的双样本计算方法
        # σ²(τ) = 1/2 * ⟨(x̄ₖ₊₁ - x̄ₖ)²⟩
        diffs = cluster_means[1:] - cluster_means[:-1]

        # 计算Allan方差
        allan_variance = 0.5 * np.mean(diffs**2)
        allan_variances.append(allan_variance)

    return np.array(allan_variances)

def save_allan_variance_to_csv(taus, variances):
    """
    将艾伦方差数据保存到CSV文件

    参数：
    taus: 平均时间数组（采样点数）
    variances: 艾伦方差数组
    """
    try:
        # 确保输出目录存在
        output_dir = ''
        os.makedirs(output_dir, exist_ok=True)

        # CSV文件路径
        csv_path = os.path.join(output_dir, 'ADEV.csv')

        # 准备数据
        data_to_save = []
        data_to_save.append(['Tau(s)', 'Allan_Variance(s^2)', 'Allan_Deviation(s)'])  # 标题行

        for i, (tau, var) in enumerate(zip(taus, variances)):
            # 计算艾伦标准差（Allan Deviation, ADEV）
            adev = np.sqrt(var)
            data_to_save.append([tau, var, adev])

        # 写入CSV文件
        with open(csv_path, 'w', newline='', encoding='utf-8-sig') as file:
            writer = csv.writer(file)
            writer.writerows(data_to_save)

        print(f"[OK] 艾伦方差数据已保存到: {csv_path}")
        print(f"  包含 {len(taus)} 个数据点")
        print("  列格式: Tau(s), Allan_Variance(s^2), Allan_Deviation(s)")

        return True

    except Exception as e:
        print(f"保存CSV文件时发生错误: {e}")
        return False

def main():
    """
    主函数
    """
    print("=" * 60)
    print("Pic6 数据预处理程序")
    print("=" * 60)

    # 读取CSV数据
    print("\n=== 读取数据 ===")
    data = read_csv_data()

    if not data:
        print("\n[ERROR] 数据预处理失败！")
        return

    # 限制前3600个数据点
    data = data[:3600]
    print(f"使用前 {len(data)} 个数据点进行计算")

    # 生成tau数组（1到1024，2的幂次）
    taus = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    print(f"Tau数组: {taus}")

    # 计算Allan方差
    print("\n=== 计算Allan方差 ===")
    variances = calculate_allan_variance(data, taus)

    # 保存数据
    print("\n=== 保存数据 ===")
    success = save_allan_variance_to_csv(taus, variances)

    if success:
        print("\n" + "=" * 60)
        print("[OK] 数据预处理完成！")
        print("  现在可以运行 pic6_new.py 进行绘图")
        print("=" * 60)
    else:
        print("\n[ERROR] 数据预处理失败！")

if __name__ == "__main__":
    main()
