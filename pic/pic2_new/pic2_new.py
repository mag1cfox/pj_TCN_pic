"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   科研论文风格绘图程序 - ADEV分析（从预处理数据读取）
*  @FileName:   pic2_new.py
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
rcParams['font.sans-serif'] = ['SimSun', '宋体']
rcParams['font.serif'] = ['Times New Roman']  # 英文使用Times New Roman（白正体）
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

def read_preprocessed_data():
    """
    读取pic2_new文件夹中的预处理数据
    返回tau和adev数据元组
    """
    csv_path = 'pic2_data.csv'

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
            if row and len(row) >= 2:  # 确保至少有2列数据
                try:
                    tau = float(row[0])
                    adev = float(row[1])
                    taus.append(tau)
                    adevs.append(adev)
                except ValueError:
                    print(f"警告：无法转换数据 '{row}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(taus)} 个Allan Deviation数据点")
        return taus, adevs

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        print("请先运行 pic2_preprocess.py 生成预处理数据")
        return [], []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return [], []

def create_research_plot(taus, adevs):
    """
    创建ADEV图表
    按照pic.txt要求：紧凑、匀称、6号字体、无网格线
    """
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

    # 设置坐标轴范围
    ax.set_xlim(min(valid_taus) * 0.8, max(valid_taus) * 1.2)

    # Y轴范围设置 - 设置合适的对数坐标范围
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

    # 设置图例 - 显示"艾伦方差"，带0.5磅细线边框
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

    # 保存图片到 pic2_new 文件夹
    output_dir = ''
    os.makedirs(output_dir, exist_ok=True)

    base_filename = 'allan_deviation_pic2'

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

    print(f"\nADEV图表已保存（符合学术论文标准）:")
    print(f"PNG格式: {png_path}")
    print(f"EPS格式: {eps_path}")
    print(f"PDF格式: {pdf_path}")
    print(f"TIF格式: {tif_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def main():
    """
    主函数
    """
    print("ADEV分析绘图程序（从预处理数据读取）")
    print("=" * 60)

    # 读取预处理数据
    print("\n=== 读取预处理数据 ===")
    taus, adevs = read_preprocessed_data()

    if not taus or not adevs:
        print("程序终止：无法读取数据")
        print("请先运行 pic2_preprocess.py 进行数据预处理")
        return

    # 创建ADEV绘图
    print("\n=== 创建ADEV图表 ===")
    create_research_plot(taus, adevs)

    print("\n" + "=" * 60)
    print("[OK] 程序执行完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
