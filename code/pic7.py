"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/17 00:30
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - 数据对比分析
*  @FileName:   pic7.py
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

def read_csv_data(csv_path):
    """
    读取CSV文件中的数据
    返回数据列表
    """
    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print(f"错误：{csv_path} 文件没有数据行")
            return []

        # 跳过标题行，提取数据（第一列是数据）
        data = []
        for row in rows[1:]:
            if row and row[0].strip():  # 确保第一列不为空
                try:
                    value = float(row[0])
                    data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[0]}' 为数字，跳过")
                    continue

        print(f"从 {csv_path} 读取了 {len(data)} 个数据点")
        return data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return []

def save_to_delay_csv(with_gcl_data, without_gcl_data):
    """
    将两列数据保存到delay.csv文件中
    第一列：with_gcl，第二列：without_gcl
    """
    try:
        output_path = '../pic/pic7/delay.csv'

        # 确保两列数据长度一致
        min_length = min(len(with_gcl_data), len(without_gcl_data))
        with_gcl_trimmed = with_gcl_data[:min_length]
        without_gcl_trimmed = without_gcl_data[:min_length]

        with open(output_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            # 写入标题行
            writer.writerow(['with_gcl', 'without_gcl'])
            # 写入数据行
            for i in range(min_length):
                writer.writerow([with_gcl_trimmed[i], without_gcl_trimmed[i]])

        print(f"数据已保存到 {output_path}，包含 {min_length} 个数据点")
        return True

    except Exception as e:
        print(f"保存delay.csv文件时发生错误：{e}")
        return False

def read_delay_csv():
    """
    读取delay.csv文件中的两列数据
    返回两个数据列表
    """
    csv_path = '../pic/pic7/delay.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：delay.csv文件没有数据行")
            return [], []

        # 跳过标题行，提取两列数据，只取前1000个数据点
        with_gcl_data = []
        without_gcl_data = []

        for i, row in enumerate(rows[1:]):
            if i >= 1000:  # 只取前1000个数据点
                break

            if row and len(row) >= 2:
                try:
                    with_gcl_value = float(row[0])
                    without_gcl_value = float(row[1])
                    with_gcl_data.append(with_gcl_value)
                    without_gcl_data.append(without_gcl_value)
                except ValueError:
                    print(f"警告：无法转换第{i+1}行数据，跳过")
                    continue

        print(f"从delay.csv读取了 {len(with_gcl_data)} 个数据点（限制前1000个）")
        return with_gcl_data, without_gcl_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return [], []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return [], []

def create_comparison_plot(with_gcl_data, without_gcl_data):
    """
    创建符合学术论文标准的对比折线图
    按照pic3.py风格，第一列数据颜色为#0293D9，第二列为#C5E0B7
    只绘制第一列的最大值、最小值和平均值
    """
    if not with_gcl_data or not without_gcl_data:
        print("没有数据可以绘图")
        return

    # 确保两列数据长度一致
    min_length = min(len(with_gcl_data), len(without_gcl_data))
    with_gcl_plot = with_gcl_data[:min_length]
    without_gcl_plot = without_gcl_data[:min_length]

    x_values = list(range(len(with_gcl_plot)))  # x轴：0到数据点数量-1

    print(f"绘制 {min_length} 个数据点的对比图表")

    # 计算第一列数据的统计信息
    data_min = min(with_gcl_plot)
    data_max = max(with_gcl_plot)
    data_mean = np.mean(with_gcl_plot)
    data_std = np.std(with_gcl_plot)

    print(f"with_gcl数据范围: {data_min:.2f} 到 {data_max:.2f}")
    print(f"with_gcl平均值: {data_mean:.2f}")

    # 创建图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制第一列数据（with_gcl）
    ax.plot(x_values, with_gcl_plot,
            color='#0293D9',  # 蓝色
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='with_gcl')  # 图例标签

    # 绘制第二列数据（without_gcl）
    ax.plot(x_values, without_gcl_plot,
            color='#C5E0B7',  # 浅绿色
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='without_gcl')  # 图例标签

    # 设置标签
    ax.set_xlabel('数据包序列号', fontsize=6)
    ax.set_ylabel('时间偏移 (ns)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围和刻度
    ax.set_xlim(0, 1000)  # x轴：0到1000

    # Y轴范围设置，包含两列数据的范围
    all_data = with_gcl_plot + without_gcl_plot
    y_min = min(all_data)
    y_max = max(all_data)
    y_range = y_max - y_min
    ax.set_ylim(y_min - y_range * 0.1, y_max + y_range * 0.1)

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 只对第一列数据添加统计信息标记点
    max_idx = np.argmax(with_gcl_plot)
    min_idx = np.argmin(with_gcl_plot)

    # 标记第一列的最大值点
    ax.plot(max_idx, data_max, marker='o', markersize=2, color='#EDB120',
            markeredgecolor='black', markeredgewidth=0.5, linestyle='', label='最大值')
    ax.text(max_idx, data_max, f'{data_max:.0f} ns', fontsize=5, color='#EDB120',
            horizontalalignment='left', verticalalignment='bottom')

    # 标记第一列的最小值点
    ax.plot(min_idx, data_min, marker='o', markersize=2, color='#000000',
            markeredgecolor='gray', markeredgewidth=0.5, linestyle='', label='最小值')
    ax.text(min_idx, data_min, f'{data_min:.0f} ns', fontsize=5, color='#000000',
            horizontalalignment='left', verticalalignment='top')

    # 第一列的平均值标记线
    ax.axhline(y=data_mean, color='#D95319', linestyle='--', alpha=0.7, linewidth=0.6, label='平均值')
    ax.text(50, data_mean, f'平均值: {data_mean:.0f} ns', fontsize=5, color='#D95319',
            verticalalignment='bottom' if data_mean > data_min else 'top')

    # 设置图例 - 2行2列摆放，放在左上角
    legend = ax.legend(loc='upper left', fontsize=6, ncol=2,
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
    output_dir = '../pic/pic7'
    os.makedirs(output_dir, exist_ok=True)

    base_filename = 'research_comparison_pic7'

    # 保存为PNG格式（高分辨率，彩图）
    png_path = os.path.join(output_dir, f'{base_filename}.png')
    plt.savefig(png_path, dpi=300, bbox_inches='tight',
                facecolor='white', edgecolor='none', format='png')

    # 保存为EPS格式（矢量图，适合学术出版）
    eps_path = os.path.join(output_dir, f'{base_filename}.eps')
    plt.savefig(eps_path, bbox_inches='tight',
                facecolor='white', edgecolor='none', format='eps')

    # 保存为PDF格式（矢量图，适合学术论文）
    pdf_path = os.path.join(output_dir, f'{base_filename}.pdf')
    plt.savefig(pdf_path, bbox_inches='tight',
                facecolor='white', edgecolor='none', format='pdf')

    # 保存为TIF格式（高分辨率，彩图）
    tif_path = os.path.join(output_dir, f'{base_filename}.tif')
    plt.savefig(tif_path, dpi=300, bbox_inches='tight',
                facecolor='white', edgecolor='none', format='tiff')

    print(f"\n对比图表已保存（符合学术论文标准）:")
    print(f"PNG格式: {png_path}")
    print(f"EPS格式: {eps_path}")
    print(f"PDF格式: {pdf_path}")
    print(f"TIF格式: {tif_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def analyze_data_distribution(with_gcl_data, without_gcl_data):
    """
    分析两组数据的分布特征
    """
    if not with_gcl_data or not without_gcl_data:
        return

    print("\n=== 数据分布分析 ===")

    # 分析with_gcl数据
    print(f"\n--- with_gcl数据 ---")
    print(f"数据点数量: {len(with_gcl_data)}")
    print(f"最小值: {min(with_gcl_data):.2f} ns")
    print(f"最大值: {max(with_gcl_data):.2f} ns")
    print(f"平均值: {np.mean(with_gcl_data):.2f} ns")
    print(f"标准差: {np.std(with_gcl_data):.2f} ns")

    # 分析without_gcl数据
    print(f"\n--- without_gcl数据 ---")
    print(f"数据点数量: {len(without_gcl_data)}")
    print(f"最小值: {min(without_gcl_data):.2f} ns")
    print(f"最大值: {max(without_gcl_data):.2f} ns")
    print(f"平均值: {np.mean(without_gcl_data):.2f} ns")
    print(f"标准差: {np.std(without_gcl_data):.2f} ns")

def main():
    """
    主函数
    """
    print("科研论文风格数据对比绘图程序")
    print("=" * 50)

    # 读取with_gcl.csv数据
    print("\n=== 读取with_gcl数据 ===")
    with_gcl_data = read_csv_data('../pic/pic7/with_gcl.csv')

    # 读取without_gcl.csv数据
    print("\n=== 读取without_gcl数据 ===")
    without_gcl_data = read_csv_data('../pic/pic7/without_gcl.csv')

    if not with_gcl_data or not without_gcl_data:
        print("程序终止：无法读取数据")
        return

    # 保存到delay.csv
    print("\n=== 保存到delay.csv ===")
    if not save_to_delay_csv(with_gcl_data, without_gcl_data):
        print("程序终止：无法保存数据")
        return

    # 读取delay.csv数据
    print("\n=== 读取delay.csv数据 ===")
    with_gcl_delay, without_gcl_delay = read_delay_csv()

    if not with_gcl_delay or not without_gcl_delay:
        print("程序终止：无法读取delay.csv数据")
        return

    # 分析数据分布
    analyze_data_distribution(with_gcl_delay, without_gcl_delay)

    # 创建对比绘图
    print("\n=== 创建科研论文风格对比图表 ===")
    create_comparison_plot(with_gcl_delay, without_gcl_delay)

    print("\n程序执行完成！")
    print("=" * 50)
    print("生成的文件:")
    print("- delay.csv: 合并的数据文件")
    print("- research_comparison_pic7.*: 数据对比图表（PNG/EPS/PDF/TIF格式）")

if __name__ == "__main__":
    main()