"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/17 10:11
*  @Project :   data
*  @Description :   从jitter1数据创建组合图（主图+概率分布子图）
*  @FileName:   test.py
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

def create_combined_plot():
    """
    创建组合图：主图显示jitter1时序数据，子图显示概率分布（位于右下角）
    """
    csv_path = 'jitter1.csv'
    output_path = 'research_jitter1_combined_pic8.tiff'

    # 读取jitter1数据
    jitter1_data = read_jitter_csv_for_plotting(csv_path, "jitter1")

    if not jitter1_data:
        print("没有jitter1数据可以绘图")
        return False

    print(f"准备绘制 {len(jitter1_data)} 个jitter1数据点的组合图")

    # 转换为numpy数组
    data = np.array(jitter1_data)
    x_values = list(range(len(jitter1_data)))

    # 计算统计信息
    data_min = np.min(data)
    data_max = np.max(data)
    data_mean = np.mean(data)
    data_std = np.std(data)

    print(f"jitter1数据范围: {data_min:.3f} 到 {data_max:.3f} μs")
    print(f"jitter1平均值: {data_mean:.3f} μs")
    print(f"jitter1标准差: {data_std:.3f} μs")

    # 创建主图 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制主图：jitter1时序图（参考pic8.py的设置）
    ax.plot(x_values, jitter1_data,
            color='#0293D9',  # 蓝色
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='测试数据')  # 图例标签

    # 设置主图标签
    ax.set_xlabel('数据包序列号', fontsize=6)
    ax.set_ylabel('时延抖动1 (μs)', fontsize=6)

    # 去掉网格线
    ax.grid(False)

    # 设置主图坐标轴范围和刻度（参考pic8.py的设置）
    ax.set_xlim(0, 1000)  # x轴：0到1000
    ax.set_ylim(-0.7, 0.95)  # y轴：-0.7到0.7

    # 设置x轴刻度，间隔为200
    ax.set_xticks([0, 200, 400, 600, 800, 1000])

    # 添加统计信息标记点
    max_idx = np.argmax(jitter1_data)
    min_idx = np.argmin(jitter1_data)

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

    # 创建子图：概率分布图（右下角）
    from mpl_toolkits.axes_grid1.inset_locator import inset_axes

    # 定义子图的位置和大小（右下角）
    sub_axes = inset_axes(ax, width="25%", height="25%", loc='lower right',
                         bbox_to_anchor=(0.05, 0.75, 0.9, 0.9),  # 相对于loc的偏移
                         bbox_transform=ax.transAxes)

    # 计算概率分布数据（步长0.05）
    x_range = np.arange(data_min - 0.5, data_max + 0.5, 0.05)
    hist_counts, bin_edges = np.histogram(data, bins=len(x_range),
                                        range=(data_min - 0.5, data_max + 0.5))

    # 计算概率分布（每个区间的频数/总频数）
    total_count = len(data)
    hist_probability = hist_counts / total_count

    # 绘制子图：概率分布柱状图
    sub_axes.bar(bin_edges[:-1], hist_probability, width=bin_edges[1] - bin_edges[0],
                color='#0293D9', alpha=0.7, edgecolor='black', linewidth=0.3)

    # 设置子图标签（字体更小，与轴更紧凑）
    sub_axes.set_xlabel('时延抖动(μs)', fontsize=4, labelpad=1)
    sub_axes.set_ylabel('概率', fontsize=4, labelpad=1)
    sub_axes.tick_params(axis='both', which='major', labelsize=4, pad=1)

    # 设置子图坐标轴范围
    sub_axes.set_xlim(data_min - 0.1, data_max + 0.1)
    sub_axes.set_ylim(0, max(hist_probability) * 1.1)

    # 添加子图边框
    for spine in sub_axes.spines.values():
        spine.set_linewidth(0.5)
        spine.set_color('black')

    # 设置主图图例（调整位置避免被子图遮挡）- 参考pic8.py放在右下角
    legend = ax.legend(loc='lower right', fontsize=5, ncol=2,
                      frameon=True, fancybox=False, shadow=False)
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置主图坐标轴刻度密度
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局
    plt.subplots_adjust(left=0.15, right=0.95, top=0.95, bottom=0.15)

    # 保存组合图
    plt.savefig(output_path, dpi=300, bbox_inches='tight',
                facecolor='white', edgecolor='none', format='tiff')

    print(f"\n组合图已保存到: {output_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")
    print(f"子图概率分布步长: 0.05 μs")

    # 关闭图表，释放内存
    plt.close()

    return True

def main():
    """
    主函数
    """
    print("jitter1组合图创建程序（主图+概率分布子图）")
    print("=" * 60)

    # 获取当前工作目录
    current_dir = os.getcwd()
    print(f"当前工作目录: {current_dir}")

    # 切换到pic8目录
    target_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(target_dir)
    print(f"切换到目录: {target_dir}")

    # 创建组合图
    if create_combined_plot():
        print("\n程序执行完成！")
        print("=" * 60)
        print("生成的文件:")
        print("- research_jitter1_combined_pic8.tiff: 组合图（时序图+概率分布子图）")
        print("  - 主图：jitter1时序数据")
        print("  - 子图：jitter1概率分布（右下角，缩小版）")
    else:
        print("\n程序执行失败！")

if __name__ == "__main__":
    main()