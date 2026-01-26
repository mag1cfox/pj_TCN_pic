"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/16 15:59
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - jitter2时序图
*  @FileName:   pic4_new_jitter2.py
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
    从pic4_new文件夹中读取jitter2数据
    只取前1000个数据点
    """
    csv_path = 'jitter2.csv'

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

        print(f"从 {csv_path} 读取了 {len(jitter_data)} 个jitter2数据点（限制前1000个）")
        return jitter_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取jitter2文件时发生错误：{e}")
        return []

def create_plot():
    """
    为jitter2数据创建符合学术论文标准的折线图
    """
    # 从CSV文件中读取数据
    jitter2_data = read_data()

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
    ax.set_ylabel('时延抖动 (μs)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置坐标轴范围和刻度
    ax.set_xlim(0, 1000)  # x轴：0到1000
    ax.set_ylim(-0.25, 0.25)  # y轴：-0.25到0.25

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 添加统计信息标记点
    # 找到最大值和最小值的位置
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

    # 设置图例 - 2行2列摆放，放在右上角
    legend = ax.legend(loc='upper right', fontsize=6, ncol=2,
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
    output_dir = ''
    os.makedirs(output_dir, exist_ok=True)
    base_filename = 'research_jitter2_pic4_new'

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

def main():
    """
    主函数
    """
    print("pic4_new jitter2时序图绘制程序")
    print("=" * 50)

    print("创建jitter2图表（从pic4_new/jitter2.csv读取）...")
    create_plot()

    print("\n程序执行完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
