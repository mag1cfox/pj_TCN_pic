"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   导出 pic4 数据到 pic4_new 用于 Origin 绘图
*  @FileName:   pic4_export_for_origin.py
**************************************
"""

import csv
import os
import numpy as np

def read_jitter_csv(csv_path):
    """
    读取jitter CSV文件（jitter1.csv 或 jitter2.csv）
    返回数据列表（只取前1000个数据点）
    """
    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print(f"错误：{csv_path} 文件没有数据行")
            return []

        # 跳过标题行，提取第二列数据，只取前1000个数据点
        jitter_data = []
        for i, row in enumerate(rows[1:]):
            if i >= 1000:  # 只取前1000个数据点
                break

            if row and len(row) >= 2 and row[1].strip():
                try:
                    value = float(row[1])  # 第二列是jitter数据
                    jitter_data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[1]}' 为数字，跳过")
                    continue

        print(f"从 {csv_path} 读取了 {len(jitter_data)} 个数据点")
        return jitter_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return []

def export_jitter1_data():
    """
    导出 jitter1 时序图数据
    """
    print("\n=== 导出 Jitter1 时序图数据 ===")

    # 读取数据
    input_path = '../pic/pic4/jitter1.csv'
    jitter1_data = read_jitter_csv(input_path)

    if not jitter1_data:
        print("跳过 jitter1 数据导出")
        return False

    # 计算统计信息
    data_min = min(jitter1_data)
    data_max = max(jitter1_data)
    data_mean = np.mean(jitter1_data)
    max_idx = np.argmax(jitter1_data)
    min_idx = np.argmin(jitter1_data)

    # 保存时序数据
    output_path = '../pic/pic4_new/jitter1_timeseries.csv'
    with open(output_path, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['序号', 'jitter1_us', '标注'])

        for i, value in enumerate(jitter1_data):
            label = ''
            if i == max_idx:
                label = '最大值'
            elif i == min_idx:
                label = '最小值'
            writer.writerow([i, value, label])

    print(f"[OK] 时序数据已保存: {output_path}")
    print(f"  数据点数: {len(jitter1_data)}")
    print(f"  范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"  平均值: {data_mean:.3f} μs")

    return True

def export_jitter2_data():
    """
    导出 jitter2 时序图数据
    """
    print("\n=== 导出 Jitter2 时序图数据 ===")

    # 读取数据
    input_path = '../pic/pic4/jitter2.csv'
    jitter2_data = read_jitter_csv(input_path)

    if not jitter2_data:
        print("跳过 jitter2 数据导出")
        return False

    # 计算统计信息
    data_min = min(jitter2_data)
    data_max = max(jitter2_data)
    data_mean = np.mean(jitter2_data)
    max_idx = np.argmax(jitter2_data)
    min_idx = np.argmin(jitter2_data)

    # 保存时序数据
    output_path = '../pic/pic4_new/jitter2_timeseries.csv'
    with open(output_path, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['序号', 'jitter2_us', '标注'])

        for i, value in enumerate(jitter2_data):
            label = ''
            if i == max_idx:
                label = '最大值'
            elif i == min_idx:
                label = '最小值'
            writer.writerow([i, value, label])

    print(f"[OK] 时序数据已保存: {output_path}")
    print(f"  数据点数: {len(jitter2_data)}")
    print(f"  范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"  平均值: {data_mean:.3f} μs")

    return True

def export_jitter1_pdf_data():
    """
    导出 jitter1 概率分布图数据
    """
    print("\n=== 导出 Jitter1 概率分布图数据 ===")

    # 读取数据
    input_path = '../pic/pic4/jitter1.csv'
    jitter1_data = read_jitter_csv(input_path)

    if not jitter1_data:
        print("跳过 jitter1 概率分布数据导出")
        return False

    # 转换为numpy数组
    data = np.array(jitter1_data)

    # 计算基本统计信息
    data_mean = np.mean(data)
    data_std = np.std(data)
    data_min = np.min(data)
    data_max = np.max(data)

    # 创建x轴范围（步长0.02）
    x_range = np.arange(data_min - 0.5, data_max + 0.5, 0.02)

    # 计算直方图数据（用于概率分布，步长0.02）
    hist_counts, bin_edges = np.histogram(data, bins=len(x_range),
                                        range=(data_min - 0.5, data_max + 0.5))

    # 计算概率分布（每个区间的频数/总频数）
    total_count = len(data)
    hist_probability = hist_counts / total_count

    # 保存概率分布数据
    output_path = '../pic/pic4_new/jitter1_pdf_distribution.csv'
    with open(output_path, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['区间中心值', '概率', '频数', '区间左边界', '区间右边界'])

        # 保存每个区间的数据
        for i in range(len(hist_probability)):
            bin_center = (bin_edges[i] + bin_edges[i+1]) / 2
            probability = hist_probability[i]
            count = hist_counts[i]
            bin_left = bin_edges[i]
            bin_right = bin_edges[i+1]
            writer.writerow([f"{bin_center:.4f}", f"{probability:.6f}", count, f"{bin_left:.4f}", f"{bin_right:.4f}"])

    print(f"[OK] 概率分布数据已保存: {output_path}")
    print(f"  数据点数: {len(data)}")
    print(f"  区间数量: {len(hist_probability)}")
    print(f"  步长: 0.02 μs")
    print(f"  均值: {data_mean:.3f} μs")
    print(f"  标准差: {data_std:.3f} μs")

    # 保存统计信息到单独文件
    stats_path = '../pic/pic4_new/jitter1_statistics.csv'
    with open(stats_path, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['统计项', '值'])
        writer.writerow(['数据点数', len(data)])
        writer.writerow(['均值', f'{data_mean:.6f}'])
        writer.writerow(['标准差', f'{data_std:.6f}'])
        writer.writerow(['最小值', f'{data_min:.6f}'])
        writer.writerow(['最大值', f'{data_max:.6f}'])
        writer.writerow(['步长', '0.02'])

    print(f"[OK] 统计信息已保存: {stats_path}")

    return True

def export_summary():
    """
    导出数据汇总说明文件
    """
    print("\n=== 生成数据说明文件 ===")

    summary_path = '../pic/pic4_new/README.txt'
    with open(summary_path, 'w', encoding='utf-8-sig') as file:
        file.write("Pic4 数据导出说明\n")
        file.write("=" * 60 + "\n\n")

        file.write("本文件夹包含用于 Origin 绘图的数据文件：\n\n")

        file.write("1. jitter1_timeseries.csv\n")
        file.write("   - 用途: Jitter1 时序图（折线图）\n")
        file.write("   - 列: 序号, jitter1_us, 标注\n")
        file.write("   - 数据点: 前1000个\n")
        file.write("   - X轴: 序号 (0-999)\n")
        file.write("   - Y轴: jitter1_us (-0.25 到 0.25)\n")
        file.write("   - 颜色: #0293D9 (蓝色)\n")
        file.write("   - 线宽: 0.8pt\n\n")

        file.write("2. jitter2_timeseries.csv\n")
        file.write("   - 用途: Jitter2 时序图（折线图）\n")
        file.write("   - 列: 序号, jitter2_us, 标注\n")
        file.write("   - 数据点: 前1000个\n")
        file.write("   - X轴: 序号 (0-999)\n")
        file.write("   - Y轴: jitter2_us (-0.25 到 0.25)\n")
        file.write("   - 颜色: #D90292 (紫红色)\n")
        file.write("   - 线宽: 0.8pt\n\n")

        file.write("3. jitter1_pdf_distribution.csv\n")
        file.write("   - 用途: Jitter1 概率分布图（柱状图）\n")
        file.write("   - 列: 区间中心值, 概率, 频数, 区间左边界, 区间右边界\n")
        file.write("   - 步长: 0.02 μs\n")
        file.write("   - X轴: 区间中心值\n")
        file.write("   - Y轴: 概率 (0 到 最大概率)\n")
        file.write("   - 颜色: #0293D9 (蓝色)\n")
        file.write("   - 透明度: 0.7\n\n")

        file.write("4. jitter1_statistics.csv\n")
        file.write("   - 用途: 统计信息\n")
        file.write("   - 内容: 均值, 标准差, 最小值, 最大值等\n\n")

        file.write("Origin 绘图提示:\n")
        file.write("-" * 60 + "\n")
        file.write("1. 时序图: Plot -> Line -> Symbol\n")
        file.write("2. 概率分布图: Plot -> Column -> Bar\n")
        file.write("3. 字体: 宋体 6pt 加粗\n")
        file.write("4. 图片尺寸: 8cm × 4.8cm\n")
        file.write("5. 导出 DPI: 300\n")

    print(f"[OK] 说明文件已保存: {summary_path}")

def main():
    """
    主函数
    """
    print("=" * 60)
    print("Pic4 数据导出程序（用于 Origin 绘图）")
    print("=" * 60)

    # 确保输出目录存在
    output_dir = '../pic/pic4_new'
    os.makedirs(output_dir, exist_ok=True)

    # 导出各图表数据
    success_count = 0

    if export_jitter1_data():
        success_count += 1

    if export_jitter2_data():
        success_count += 1

    if export_jitter1_pdf_data():
        success_count += 1

    # 生成说明文件
    export_summary()

    print("\n" + "=" * 60)
    print(f"[OK] 数据导出完成！")
    print(f"  成功导出 {success_count}/3 个图表数据")
    print(f"  数据保存在: {output_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()
