"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/16 15:59
*  @Project :   data
*  @Description :   科研论文风格绘图程序
*  @FileName:   pic3.py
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

def extract_data_from_1024():
    """
    从1024-delay.csv文件中提取数据并保存为pic3_data.csv
    提取第二列数据，保留小数点后2位，第一列为数据名"delay_us"
    """
    source_path = '../pic/pic3/1024-delay.csv'
    output_path = '../pic/pic3/pic3_data.csv'

    try:
        # 读取原始数据，尝试多种编码
        import codecs
        file_content = None
        encodings = ['utf-8-sig', 'utf-8', 'gbk', 'gb2312', 'latin-1']

        for encoding in encodings:
            try:
                with open(source_path, 'r', encoding=encoding) as file:
                    file_content = file.read()
                print(f"成功使用 {encoding} 编码读取文件")
                break
            except UnicodeDecodeError:
                continue

        if file_content is None:
            print("错误：无法读取文件，尝试了多种编码方式")
            return False

        # 解析CSV内容
        lines = file_content.strip().split('\n')
        rows = [line.split(',') for line in lines]

        if len(rows) <= 1:
            print("错误：原始CSV文件没有数据行")
            return False

        # 提取第二列数据（跳过标题行）
        delay_data = []
        for row in rows[1:]:
            if row and len(row) >= 2 and row[1].strip():
                try:
                    # 提取第二列的数值数据（已经是微秒单位）
                    value = float(row[1])
                    delay_data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[1]}' 为数字，跳过")
                    continue

        print(f"成功提取 {len(delay_data)} 个数据点")

        # 保存为新的CSV文件
        with open(output_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            # 写入标题行
            writer.writerow(['序号', 'delay_us'])
            # 写入数据行，第一列是序号，第二列是delay_us（保留小数点后2位）
            for i, delay in enumerate(delay_data, 1):
                writer.writerow([i, round(delay, 2)])

        print(f"数据已保存到 {output_path}")
        return True

    except FileNotFoundError:
        print(f"错误：找不到文件 {source_path}")
        return False
    except Exception as e:
        print(f"提取数据时发生错误：{e}")
        return False

def read_csv_data():
    """
    读取pic3_data.csv文件，直接使用原始数据，不进行扩展
    返回数据列表
    """
    csv_path = '../pic/pic3/pic3_data.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return []

        # 跳过标题行，提取数据（第二列delay_us列）
        data = []
        for row in rows[1:]:
            if row and len(row) >= 2 and row[1].strip():  # 确保有第二列且不为空
                try:
                    value = float(row[1])  # 第二列是delay_us数据
                    data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[1]}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(data)} 个数据点")
        return data

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return []

def create_research_plot(data):
    """
    创建符合学术论文标准的折线图
    按照pic.txt要求：紧凑、匀称、6号字体、无网格线
    """
    if not data:
        print("没有数据可以绘图")
        return

    # 直接使用所有数据
    plot_data = data
    x_values = list(range(1, len(plot_data) + 1))  # x轴：1到数据点数量

    print(f"绘制 {len(plot_data)} 个数据点")

    # 计算统计信息
    data_min = min(plot_data)
    data_max = max(plot_data)
    data_mean = np.mean(plot_data)
    data_std = np.std(plot_data)

    print(f"数据范围: {data_min:.2f} 到 {data_max:.2f} μs")
    print(f"平均值: {data_mean:.2f} μs")

    # 创建图形 - 控制宽度不超过8cm（约3.15英寸），使用紧凑布局
    fig_width_cm = 8  # 8cm宽度
    fig_width_in = fig_width_cm / 2.54  # 转换为英寸
    fig_height_in = fig_width_in * 0.6  # 高度按比例调整

    fig, ax = plt.subplots(1, 1, figsize=(fig_width_in, fig_height_in))

    # 绘制折线图 - 使用指定的颜色
    ax.plot(x_values, plot_data,
            color='#0293D9',  # 新的蓝色
            linewidth=0.8,  # 约0.2mm
            solid_capstyle='round',
            solid_joinstyle='round',
            label='测试数据')  # 图例标签

    # 设置标签（去掉标题，按要求图的题目置于图的下方）
    ax.set_xlabel('测试时间 (s)', fontsize=6)
    ax.set_ylabel('时延(μs)', fontsize=6)

    # 去掉网格线（二维插图去掉网格线）
    ax.grid(False)

    # 设置坐标轴范围和刻度
    data_points = len(plot_data)
    ax.set_xlim(0, data_points)  # x轴：0到数据点数量
    ax.set_ylim(16.7, 17.1)  # y轴：16.6到17.1

    # 设置x轴刻度，根据数据点数量调整
    if data_points == 3600:
        ax.set_xticks([0, 1000, 2000, 3000, 3600])
    else:
        # 每1000个点设置一个刻度，最后一个刻度为数据点数量
        interval = max(1000, data_points // 4)
        ticks = list(range(0, data_points + 1, interval))
        if ticks[-1] != data_points:
            ticks.append(data_points)
        ax.set_xticks(ticks)

    # 添加统计信息标记点
    # 找到最大值和最小值的位置
    max_idx = np.argmax(plot_data)
    min_idx = np.argmin(plot_data)

    # 标记最大值点
    ax.plot(max_idx + 1, data_max, marker='o', markersize=2, color='#EDB120',
            markeredgecolor='black', markeredgewidth=0.5, linestyle='', label='最大值')
    ax.text(max_idx + 1, data_max, f'{data_max:.2f} μs', fontsize=5, color='#EDB120',
            horizontalalignment='left', verticalalignment='bottom')

    # 标记最小值点
    ax.plot(min_idx + 1, data_min, marker='o', markersize=2, color='#000000',
            markeredgecolor='gray', markeredgewidth=0.5, linestyle='', label='最小值')
    ax.text(min_idx + 1, data_min, f'{data_min:.2f} μs', fontsize=5, color='#000000',
            horizontalalignment='left', verticalalignment='top')

    # 平均值标记线
    ax.axhline(y=data_mean, color='#D95319', linestyle='--', alpha=0.7, linewidth=0.6, label='平均值')
    ax.text(50, data_mean, f'平均值: {data_mean:.2f} μs', fontsize=5, color='#D95319',
            verticalalignment='bottom' if data_mean > data_min else 'top')

    # 设置图例 - 2行2列摆放，放在右上角
    legend = ax.legend(loc='upper right', fontsize=6, ncol=2,
                      frameon=True, fancybox=False, shadow=False)
    # 设置图例边框为0.5磅细线（0.5磅 = 0.176mm ≈ 0.18像素）
    frame = legend.get_frame()
    frame.set_linewidth(0.5)
    frame.set_edgecolor('black')
    frame.set_facecolor('white')

    # 设置坐标轴刻度密度，确保字体与线条不重叠
    ax.tick_params(axis='both', which='major', labelsize=6, width=0.3, length=2)

    # 调整布局 - 紧凑、匀称，为统计信息标签留出空间
    plt.subplots_adjust(left=0.2, right=0.95, top=0.95, bottom=0.15)

    # 保存图片
    output_dir = '../pic/pic3'
    os.makedirs(output_dir, exist_ok=True)

    base_filename = 'research_current_delay_pic3'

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

    print(f"\n图表已保存（符合学术论文标准）:")
    print(f"PNG格式: {png_path}")
    print(f"EPS格式: {eps_path}")
    print(f"PDF格式: {pdf_path}")
    print(f"TIF格式: {tif_path}")
    print(f"图片宽度: {fig_width_cm}cm (符合≤8cm要求)")

    # 关闭图表，释放内存
    plt.close()

def analyze_data_distribution(data):
    """
    分析数据分布特征
    """
    if not data:
        return

    plot_data = data  # 直接使用所有数据

    # 计算统计值
    data_min = min(plot_data)
    data_max = max(plot_data)
    data_mean = np.mean(plot_data)
    data_median = np.median(plot_data)
    data_std = np.std(plot_data)
    data_var = np.var(plot_data)
    q1, q2, q3 = np.percentile(plot_data, [25, 50, 75])
    iqr = q3 - q1

    # 计算异常值
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = [x for x in plot_data if x < lower_bound or x > upper_bound]
    outlier_ratio = len(outliers)/len(plot_data)*100

    print("\n=== 数据分布分析 ===")
    print(f"数据点数量: {len(plot_data)}")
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
    print("科研论文风格绘图程序")
    print("=" * 50)

    # 提取数据
    print("\n=== 提取数据 ===")
    if not extract_data_from_1024():
        print("数据提取失败，程序终止")
        return

    # 读取CSV数据
    print("\n=== 读取数据 ===")
    data = read_csv_data()

    if not data:
        print("程序终止：无法读取数据")
        return

    # 分析数据分布
    analyze_data_distribution(data)

    # 创建绘图
    print("\n=== 创建科研论文风格图表 ===")
    create_research_plot(data)

    print("\n程序执行完成！")

if __name__ == "__main__":
    main()