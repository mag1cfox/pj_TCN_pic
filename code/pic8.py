"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/17 00:55
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - 时延抖动分析
*  @FileName:   pic8.py
**************************************
"""

import csv
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt
from matplotlib import rcParams

# 设置科研论文风格的字体和参数（按照pic.txt要求）
plt.style.use('default')  # 使用默认样式
rcParams['font.family'] = 'sans-serif'  # 中文使用宋体
rcParams['font.sans-serif'] = ['SimSun', '宋体']  # 中文使用宋体
rcParams['font.size'] = 6  # 6号字体
rcParams['axes.labelsize'] = 6
rcParams['axes.titlesize'] = 6
rcParams['xtick.labelsize'] = 6
rcParams['ytick.labelsize'] = 6
rcParams['legend.fontsize'] = 6
rcParams['figure.titlesize'] = 6
rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
rcParams['axes.grid'] = False  # 二维插图去掉网格线
rcParams['lines.linewidth'] = 0.8  # 线条约为0.2mm（在300dpi下）
rcParams['axes.linewidth'] = 0.3  # 坐标轴线条约0.1mm
rcParams['xtick.major.width'] = 0.3
rcParams['ytick.major.width'] = 0.3
rcParams['grid.linewidth'] = 0.6  # 坐标内线条约0.2mm
rcParams['axes.spines.top'] = False
rcParams['axes.spines.right'] = False
rcParams['axes.spines.bottom'] = True
rcParams['axes.spines.left'] = True

def read_delay_data():
    """
    读取pic/pic8/delay.csv文件中的时延数据
    返回时延数据列表
    """
    csv_path = '../pic/pic8/delay.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return []

        # 跳过标题行，提取时延数据，只取前1000个数据点
        delay_data = []
        for i, row in enumerate(rows[1:]):
            if i >= 1000:  # 只取前1000个数据点
                break

            if row and row[0].strip():  # 确保第一列不为空
                try:
                    value = float(row[0])
                    delay_data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[0]}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(delay_data)} 个时延数据点（限制前1000个）")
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

    print(f"成功计算 {len(jitter1)} 个jitter1数据点（后数据减前数据，第一个减平均值）")
    print(f"平均值: {mean_delay:.3f} μs")
    print(f"第一个jitter1值: {jitter1[0]:.3f} μs")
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

    print(f"成功计算 {len(jitter2)} 个jitter2数据点（每个数据减去最小值）")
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

    # 计算平均值
    mean_delay = sum(delay_data) / len(delay_data)
    jitter3 = []

    # 所有数据点：当前数值减去平均值
    for delay in delay_data:
        jitter_value = delay - mean_delay
        jitter3.append(jitter_value)

    print(f"成功计算 {len(jitter3)} 个jitter3数据点（当前数值减去平均值）")
    print(f"平均值: {mean_delay:.3f} μs")
    return jitter3

def save_jitter_data(jitter1, jitter2, jitter3):
    """
    保存jitter1、jitter2和jitter3数据到CSV文件，保留原始精度
    """
    try:
        output_dir = '../pic/pic8'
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

        print(f"\njitter1数据已保存到: {jitter1_path}")
        print(f"jitter2数据已保存到: {jitter2_path}")
        print(f"jitter3数据已保存到: {jitter3_path}")
        return True

    except Exception as e:
        print(f"保存jitter数据时发生错误：{e}")
        return False

def read_jitter_csv_for_plotting(csv_path, data_name):
    """
    从CSV文件中读取jitter数据用于绘图
    读取第二列数据作为绘图数据，只取前1000个数据点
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

        print(f"从 {csv_path} 读取了 {len(jitter_data)} 个{data_name}数据点（限制前1000个）")
        return jitter_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取{data_name}文件时发生错误：{e}")
        return []

def create_jitter1_plot():
    """
    为jitter1数据创建符合学术论文标准的折线图
    从jitter1.csv文件中读取数据
    """
    csv_path = '../pic/pic8/jitter1.csv'

    # 从CSV文件中读取数据
    jitter1_data = read_jitter_csv_for_plotting(csv_path, "jitter1")

    if not jitter1_data:
        print("没有jitter1数据可以绘图")
        return

    plot_data = jitter1_data
    x_values = list(range(len(plot_data)))  # x轴：0到数据点数量-1

    print(f"绘制 {len(plot_data)} 个jitter1数据点")

    # 计算统计信息
    data_min = min(plot_data)
    data_max = max(plot_data)
    data_mean = np.mean(plot_data)
    data_std = np.std(plot_data)

    print(f"jitter1数据范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"jitter1平均值: {data_mean:.3f} μs")

    # 创建图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制折线图
    ax.plot(x_values, plot_data,
            color='#0293D9',  # 蓝色
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='测试数据')  # 图例标签

    # 设置标签
    ax.set_xlabel('数据包序列号', fontsize=6)
    ax.set_ylabel('时延抖动1 (μs)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围和刻度
    ax.set_xlim(0, 1000)  # x轴：0到1000
    ax.set_ylim(-0.7, 0.7)  # y轴：-0.7到0.7

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 添加统计信息标记点
    max_idx = np.argmax(plot_data)
    min_idx = np.argmin(plot_data)

    # 标记最大值点
    ax.plot(max_idx, data_max, marker='o', markersize=2, color='#EDB120',
            markeredgecolor='black', markeredgewidth=0.5, linestyle='', label='最大值')
    ax.text(max_idx, data_max, f'{data_max:.3f} μs', fontsize=5, color='#EDB120',
            horizontalalignment='left', verticalalignment='bottom')

    # 标记最小值点
    ax.plot(min_idx, data_min, marker='o', markersize=2, color='#000000',
            markeredgecolor='gray', markeredgewidth=0.5, linestyle='', label='最小值')
    ax.text(min_idx, data_min, f'{data_min:.3f} μs', fontsize=5, color='#000000',
            horizontalalignment='left', verticalalignment='top')

    # 平均值标记线
    ax.axhline(y=data_mean, color='#D95319', linestyle='--', alpha=0.7, linewidth=0.6, label='平均值')
    ax.text(50, data_mean, f'平均值: {data_mean:.3f} μs', fontsize=5, color='#D95319',
            verticalalignment='bottom' if data_mean > data_min else 'top')

    # 设置图例 - 2行2列摆放，放在右下角
    legend = ax.legend(loc='lower right', fontsize=6, ncol=2,
                      frameon=True, fancybox=False, shadow=False)
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = '../pic/pic8'
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter1_pic8'

    # 保存为多种格式
    formats = ['png', 'eps', 'pdf', 'tiff']
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        if fmt == 'tiff':
            plt.savefig(file_path, dpi=300, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format='tiff')
        else:
            plt.savefig(file_path, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format=fmt)

    print(f"\njitter1图表已保存（符合学术论文标准）:")
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        print(f"{fmt.upper()}格式: {file_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def create_jitter2_plot():
    """
    为jitter2数据创建符合学术论文标准的折线图
    从jitter2.csv文件中读取数据
    """
    csv_path = '../pic/pic8/jitter2.csv'

    # 从CSV文件中读取数据
    jitter2_data = read_jitter_csv_for_plotting(csv_path, "jitter2")

    if not jitter2_data:
        print("没有jitter2数据可以绘图")
        return

    plot_data = jitter2_data
    x_values = list(range(len(plot_data)))  # x轴：0到数据点数量-1

    print(f"绘制 {len(plot_data)} 个jitter2数据点")

    # 计算统计信息
    data_min = min(plot_data)
    data_max = max(plot_data)
    data_mean = np.mean(plot_data)
    data_std = np.std(plot_data)

    print(f"jitter2数据范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"jitter2平均值: {data_mean:.3f} μs")

    # 创建图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制折线图
    ax.plot(x_values, plot_data,
            color='#D90292',  # 紫红色，与jitter1区分
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='测试数据')  # 图例标签

    # 设置标签
    ax.set_xlabel('数据包序列号', fontsize=6)
    ax.set_ylabel('时延抖动2 (μs)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围和刻度
    ax.set_xlim(0, 1000)  # x轴：0到1000
    ax.set_ylim(-0.85, 0.85)  # y轴：-0.85到0.85

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 添加统计信息标记点
    max_idx = np.argmax(plot_data)
    min_idx = np.argmin(plot_data)

    # 标记最大值点
    ax.plot(max_idx, data_max, marker='o', markersize=2, color='#EDB120',
            markeredgecolor='black', markeredgewidth=0.5, linestyle='', label='最大值')
    ax.text(max_idx, data_max, f'{data_max:.3f} μs', fontsize=5, color='#EDB120',
            horizontalalignment='left', verticalalignment='bottom')

    # 标记最小值点
    ax.plot(min_idx, data_min, marker='o', markersize=2, color='#000000',
            markeredgecolor='gray', markeredgewidth=0.5, linestyle='', label='最小值')
    ax.text(min_idx, data_min, f'{data_min:.3f} μs', fontsize=5, color='#000000',
            horizontalalignment='left', verticalalignment='top')

    # 平均值标记线
    ax.axhline(y=data_mean, color='#D95319', linestyle='--', alpha=0.7, linewidth=0.6, label='平均值')
    ax.text(50, data_mean, f'平均值: {data_mean:.3f} μs', fontsize=5, color='#D95319',
            verticalalignment='bottom' if data_mean > data_min else 'top')

    # 设置图例 - 2行2列摆放，放在右下角
    legend = ax.legend(loc='lower right', fontsize=6, ncol=2,
                      frameon=True, fancybox=False, shadow=False)
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = '../pic/pic8'
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter2_pic8'

    # 保存为多种格式
    formats = ['png', 'eps', 'pdf', 'tiff']
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        if fmt == 'tiff':
            plt.savefig(file_path, dpi=300, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format='tiff')
        else:
            plt.savefig(file_path, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format=fmt)

    print(f"\njitter2图表已保存（符合学术论文标准）:")
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        print(f"{fmt.upper()}格式: {file_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def create_jitter3_plot():
    """
    为jitter3数据创建符合学术论文标准的折线图
    从jitter3.csv文件中读取数据
    """
    csv_path = '../pic/pic8/jitter3.csv'

    # 从CSV文件中读取数据
    jitter3_data = read_jitter_csv_for_plotting(csv_path, "jitter3")

    if not jitter3_data:
        print("没有jitter3数据可以绘图")
        return

    plot_data = jitter3_data
    x_values = list(range(len(plot_data)))  # x轴：0到数据点数量-1

    print(f"绘制 {len(plot_data)} 个jitter3数据点")

    # 计算统计信息
    data_min = min(plot_data)
    data_max = max(plot_data)
    data_mean = np.mean(plot_data)
    data_std = np.std(plot_data)

    print(f"jitter3数据范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"jitter3平均值: {data_mean:.3f} μs")

    # 创建图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制折线图
    ax.plot(x_values, plot_data,
            color='#7E2F8E',  # 紫色，与jitter1和jitter2区分
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='测试数据')  # 图例标签

    # 设置标签
    ax.set_xlabel('数据包序列号', fontsize=6)
    ax.set_ylabel('时延抖动3 (μs)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围和刻度
    ax.set_xlim(0, 1000)  # x轴：0到1000
    ax.set_ylim(-0.85, 0.85)  # y轴：-0.85到0.85

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 添加统计信息标记点
    max_idx = np.argmax(plot_data)
    min_idx = np.argmin(plot_data)

    # 标记最大值点
    ax.plot(max_idx, data_max, marker='o', markersize=2, color='#EDB120',
            markeredgecolor='black', markeredgewidth=0.5, linestyle='', label='最大值')
    ax.text(max_idx, data_max, f'{data_max:.3f} μs', fontsize=5, color='#EDB120',
            horizontalalignment='left', verticalalignment='bottom')

    # 标记最小值点
    ax.plot(min_idx, data_min, marker='o', markersize=2, color='#000000',
            markeredgecolor='gray', markeredgewidth=0.5, linestyle='', label='最小值')
    ax.text(min_idx, data_min, f'{data_min:.3f} μs', fontsize=5, color='#000000',
            horizontalalignment='left', verticalalignment='top')

    # 平均值标记线
    ax.axhline(y=data_mean, color='#D95319', linestyle='--', alpha=0.7, linewidth=0.6, label='平均值')
    ax.text(50, data_mean, f'平均值: {data_mean:.3f} μs', fontsize=5, color='#D95319',
            verticalalignment='bottom' if data_mean > data_min else 'top')

    # 设置图例 - 2行2列摆放，放在右下角
    legend = ax.legend(loc='lower right', fontsize=6, ncol=2,
                      frameon=True, fancybox=False, shadow=False)
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = '../pic/pic8'
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter3_pic8'

    # 保存为多种格式
    formats = ['png', 'eps', 'pdf', 'tiff']
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        if fmt == 'tiff':
            plt.savefig(file_path, dpi=300, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format='tiff')
        else:
            plt.savefig(file_path, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format=fmt)

    print(f"\njitter3图表已保存（符合学术论文标准）:")
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        print(f"{fmt.upper()}格式: {file_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def analyze_jitter_distribution(jitter1_data, jitter2_data, jitter3_data):
    """
    分析三种时延抖动数据的分布特征
    """
    if not jitter1_data and not jitter2_data and not jitter3_data:
        return

    print("\n=== 时延抖动数据分析 ===")

    if jitter1_data:
        analyze_single_jitter(jitter1_data, "jitter1（相邻周期时延差值）")

    if jitter2_data:
        analyze_single_jitter(jitter2_data, "jitter2（与最小时延的差值）")

    if jitter3_data:
        analyze_single_jitter(jitter3_data, "jitter3（当前数值减去平均值）")

def create_jitter1_pdf_plot():
    """
    为jitter1数据创建概率分布图
    从jitter1.csv文件中读取数据，绘制概率分布图
    """
    csv_path = '../pic/pic8/jitter1.csv'

    # 从CSV文件中读取数据
    jitter1_data = read_jitter_csv_for_plotting(csv_path, "jitter1")

    if not jitter1_data:
        print("没有jitter1数据可以绘制概率分布图")
        return

    print(f"绘制 {len(jitter1_data)} 个jitter1数据点的概率分布图")

    # 转换为numpy数组
    data = np.array(jitter1_data)

    # 计算基本统计信息
    data_mean = np.mean(data)
    data_std = np.std(data)
    data_min = np.min(data)
    data_max = np.max(data)

    print(f"jitter1数据范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"jitter1平均值: {data_mean:.3f} μs")
    print(f"jitter1标准差: {data_std:.3f} μs")

    # 创建x轴范围（步长0.02）
    x_range = np.arange(data_min - 0.5, data_max + 0.5, 0.02)

    # 计算直方图数据（用于概率分布，步长0.02）
    hist_counts, bin_edges = np.histogram(data, bins=len(x_range),
                                        range=(data_min - 0.5, data_max + 0.5))

    # 计算概率分布（每个区间的频数/总频数）
    total_count = len(data)
    hist_probability = hist_counts / total_count

    print(f"概率分布数据生成完成，步长: 0.02 μs")

    # 创建图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制柱状图（概率分布）
    ax.bar(bin_edges[:-1], hist_probability, width=bin_edges[1] - bin_edges[0],
           color='#0293D9',  # 蓝色
           alpha=0.7,
           edgecolor='black',
           linewidth=0.3,
           label='概率分布')

    # 设置标签
    ax.set_xlabel('时延抖动1 (μs)', fontsize=6)
    ax.set_ylabel('概率', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围
    ax.set_xlim(data_min - 0.1, data_max + 0.1)
    ax.set_ylim(0, max(hist_probability) * 1.1)

    # 设置x轴刻度，合理间隔（步长0.02，刻度间隔0.1）
    x_ticks = np.arange(np.floor(data_min * 5) / 5, np.ceil(data_max * 5) / 5 + 0.1, 0.1)
    ax.set_xticks(x_ticks)

    # 添加统计信息文本
    stats_text = f'均值: {data_mean:.3f} μs\n标准差: {data_std:.3f} μs'
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, fontsize=5,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    # 设置图例
    legend = ax.legend(loc='upper right', fontsize=5,
                      frameon=True, fancybox=False, shadow=False,
                      borderpad=0.4, labelspacing=0.3)
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度和加粗
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)
    for tick in ax.get_xticklabels():
        tick.set_fontweight('bold')
    for tick in ax.get_yticklabels():
        tick.set_fontweight('bold')

    # 调整布局
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = '../pic/pic8'
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter1_pdf_pic8'

    # 保存为多种格式
    formats = ['png', 'eps', 'pdf', 'tiff']
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        if fmt == 'tiff':
            plt.savefig(file_path, dpi=300, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format='tiff')
        else:
            plt.savefig(file_path, bbox_inches='tight',
                        facecolor='white', edgecolor='none', format=fmt)

    print(f"\njitter1概率分布图表已保存（符合学术论文标准）:")
    for fmt in formats:
        file_path = os.path.join(output_dir, f'{base_filename}.{fmt}')
        print(f"{fmt.upper()}格式: {file_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")
    print(f"概率分布步长: 0.02 μs")

    # 关闭图表，释放内存
    plt.close()

def analyze_single_jitter(data, name):
    """
    分析单个jitter数据集的分布特征
    """
    # 计算统计值
    data_min = min(data)
    data_max = max(data)
    data_mean = np.mean(data)
    data_median = np.median(data)
    data_std = np.std(data)
    data_var = np.var(data)
    q1, q2, q3 = np.percentile(data, [25, 50, 75])
    iqr = q3 - q1

    # 计算异常值
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = [x for x in data if x < lower_bound or x > upper_bound]
    outlier_ratio = len(outliers)/len(data)*100

    print(f"\n--- {name} ---")
    print(f"数据点数量: {len(data)}")
    print(f"最小值: {data_min:.2f} μs")
    print(f"最大值: {data_max:.2f} μs")
    print(f"平均值: {data_mean:.2f} μs")
    print(f"中位数: {data_median:.2f} μs")
    print(f"标准差: {data_std:.2f} μs")
    print(f"方差: {data_var:.2f}")
    print(f"第一四分位数 (Q1): {q1:.2f} μs")
    print(f"第二四分位数 (Q2/中位数): {q2:.2f} μs")
    print(f"第三四分位数 (Q3): {q3:.2f} μs")
    print(f"四分位距 (IQR): {iqr:.2f} μs")
    print(f"异常值数量: {len(outliers)}")
    print(f"异常值比例: {outlier_ratio:.2f}%")

def main():
    """
    主函数
    """
    print("时延抖动分析与绘图程序")
    print("=" * 50)

    # 读取时延数据
    print("\n=== 读取时延数据 ===")
    delay_data = read_delay_data()

    if not delay_data:
        print("程序终止：无法读取时延数据")
        return

    print(f"成功读取 {len(delay_data)} 个时延数据点")

    # 计算三种时延抖动
    print("\n=== 计算时延抖动 ===")

    # 计算jitter1（后一个数据减前一个数据，第一个数据减平均值）
    print("计算jitter1（后数据减前数据，第一个减平均值）...")
    jitter1 = calculate_jitter1(delay_data)

    # 计算jitter2（每个数据减去最小值）
    print("计算jitter2（每个数据减去最小值）...")
    jitter2 = calculate_jitter2(delay_data)

    # 计算jitter3（当前数值减去平均值）
    print("计算jitter3（当前数值减去平均值）...")
    jitter3 = calculate_jitter3(delay_data)

    if not jitter1 and not jitter2 and not jitter3:
        print("程序终止：无法计算时延抖动")
        return

    # 保存jitter数据到CSV文件
    print("\n=== 保存jitter数据 ===")
    if not save_jitter_data(jitter1, jitter2, jitter3):
        print("保存数据失败，程序终止")
        return

    # 分析数据分布
    print("\n=== 分析数据分布 ===")
    analyze_jitter_distribution(jitter1, jitter2, jitter3)

    # 创建图表（从CSV文件读取数据）
    print("\n=== 创建科研论文风格图表 ===")

    print("创建jitter1图表（从jitter1.csv读取）...")
    create_jitter1_plot()

    print("创建jitter2图表（从jitter2.csv读取）...")
    create_jitter2_plot()

    print("创建jitter3图表（从jitter3.csv读取）...")
    create_jitter3_plot()

    print("创建jitter1概率分布图表（从jitter1.csv读取）...")
    create_jitter1_pdf_plot()

    print("\n程序执行完成！")
    print("=" * 50)
    print("生成的文件:")
    print("- jitter1.csv: 时延抖动1数据（后数据减前数据，第一个减平均值）")
    print("- jitter2.csv: 时延抖动2数据（每个数据减去最小值）")
    print("- jitter3.csv: 时延抖动3数据（当前数值减去平均值）")
    print("- research_jitter1_pic8.*: jitter1的图表（PNG/EPS/PDF/TIF格式）")
    print("- research_jitter2_pic8.*: jitter2的图表（PNG/EPS/PDF/TIF格式）")
    print("- research_jitter3_pic8.*: jitter3的图表（PNG/EPS/PDF/TIF格式）")
    print("- research_jitter1_pdf_pic8.*: jitter1概率分布图表（PNG/EPS/PDF/TIF格式）")

if __name__ == "__main__":
    main()