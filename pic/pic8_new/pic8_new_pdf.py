"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/17 00:55
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - jitter1概率分布图
*  @FileName:   pic8_new_pdf.py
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
rcParams['font.weight'] = 'bold'  # 全局字体加粗
rcParams['axes.labelsize'] = 6
rcParams['axes.labelweight'] = 'bold'  # 坐标轴标签加粗
rcParams['axes.titlesize'] = 6
rcParams['axes.titleweight'] = 'bold'  # 标题加粗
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

def read_data():
    """
    从pic8_new文件夹中读取jitter1数据
    只取前1000个数据点
    """
    csv_path = 'jitter1.csv'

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

        print(f"从 {csv_path} 读取了 {len(jitter_data)} 个jitter1数据点（限制前1000个）")
        return jitter_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取jitter1文件时发生错误：{e}")
        return []

def create_plot():
    """
    为jitter1数据创建概率分布图
    """
    # 从CSV文件中读取数据
    jitter1_data = read_data()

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
    output_dir = ''
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter1_pdf_pic8_new'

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

def main():
    """
    主函数
    """
    print("pic8_new jitter1概率分布图绘制程序")
    print("=" * 50)

    print("创建jitter1概率分布图表（从pic8_new/jitter1.csv读取）...")
    create_plot()

    print("\n程序执行完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
