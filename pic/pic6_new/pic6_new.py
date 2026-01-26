"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/16 15:59
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - Allan Deviation图
*  @FileName:   pic6_new.py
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

def read_data():
    """
    从pic6_new文件夹中读取ADEV数据
    """
    csv_path = 'ADEV.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return [], []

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
        return taus, adevs

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return [], []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return [], []

def create_plot():
    """
    创建ADEV图表
    参考pic2.py的艾伦方差分析图表风格
    """
    taus, adevs = read_data()

    if not taus or not adevs:
        print("没有数据可以绘制图表")
        return

    print(f"绘制ADEV图表，使用 {len(taus)} 个数据点")

    # 转换为numpy数组
    valid_taus = np.array(taus)
    valid_adevs = np.array(adevs)

    print(f"有效数据点数: {len(valid_adevs)}")

    # 创建对数坐标图形 - 控制宽度不超过8cm
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制ADEV图表（对数坐标）
    ax.loglog(valid_taus, valid_adevs,
              color='#0293D9',  # 新的蓝色
              linewidth=0.8,  # 约0.2mm
              solid_capstyle='round',
              solid_joinstyle='round',
              marker='o', markersize=3,
              label='ADEV')  # 图例标签

    # 设置标签
    ax.set_xlabel('观察间隔（s）', fontsize=6)
    ax.set_ylabel('ADEV (s)', fontsize=6)

    # 去掉网格线（二维插图去掉网格线）
    ax.grid(False)

    # 设置坐标轴范围 - 参考pic2.py的范围设置
    ax.set_xlim(min(valid_taus) * 0.8, max(valid_taus) * 1.2)

    # Y轴范围设置 - 根据计算结果灵活调整
    min_adev = np.min(valid_adevs)
    max_adev = np.max(valid_adevs)
    ax.set_ylim(min_adev * 0.1, max_adev * 10)  # 在对数坐标下扩大范围

    # 设置x轴和y轴直接显示10的幂次格式
    from matplotlib.ticker import FuncFormatter, LogLocator

    # 自定义格式化函数，直接显示10的幂次
    def power_10_formatter(x, pos):
        if x <= 0:
            return ""
        # 计算幂次
        power = np.log10(x)
        # 如果是整数幂次，显示为10^power格式
        if abs(power - round(power)) < 0.1:  # 允许小的浮点误差
            power_int = int(round(power))
            return f"10$^{{{power_int}}}$"
        else:
            return ""

    # Y轴设置 - 直接显示10的幂次
    ax.yaxis.set_major_formatter(FuncFormatter(power_10_formatter))
    ax.yaxis.set_major_locator(LogLocator(base=10.0, numticks=8))  # 对数刻度

    # X轴设置 - 直接显示10的幂次
    ax.xaxis.set_major_formatter(FuncFormatter(power_10_formatter))
    ax.xaxis.set_major_locator(LogLocator(base=10.0, numticks=8))  # 对数刻度

    # 设置图例 - 显示"ADEV"，带0.5磅细线边框
    legend = ax.legend(loc='upper right', fontsize=6,
                      frameon=True, fancybox=False, shadow=False)
    # 设置图例边框为0.5磅细线
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局 - 紧凑、匀称
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = ''
    os.makedirs(output_dir, exist_ok=True)

    base_filename = 'allan_deviation_pic6_new'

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

    print(f"\nADEV图表已保存（符合学术论文标准）:")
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
    print("pic6_new Allan Deviation图绘制程序")
    print("=" * 50)

    print("创建ADEV图表（从pic6_new/ADEV.csv读取）...")
    create_plot()

    print("\n程序执行完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
