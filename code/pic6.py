"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/11/16 15:59
*  @Project :   data
*  @Description :   科研论文风格绘图程序
*  @FileName:   pic6.py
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

def read_source_data():
    """
    读取pic/pic6/pic5_data.csv文件中的时间误差数据
    返回数据列表
    """
    csv_path = '../pic/pic6/pic5_data.csv'

    try:
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("错误：CSV文件没有数据行")
            return []

        # 跳过标题行，提取数据
        data = []
        for i, row in enumerate(rows[1:], 1):  # 从第2行开始，i为行号
            if row and row[0].strip():  # 确保不是空行
                try:
                    value = float(row[0])
                    data.append(value)

                    # 只提取前3600个数据点
                    if len(data) >= 3600:
                        print(f"已达到3600个数据点，停止读取")
                        break
                except ValueError:
                    print(f"警告：无法转换数据 '{row[0]}' 为数字，跳过")
                    continue

        print(f"成功读取 {len(data)} 个时间误差数据点（限制前3600个）")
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
    与pic2.py保持一致，保存到ADEV.csv
    """
    try:
        # 确保输出目录存在
        output_dir = '../pic/pic6'
        os.makedirs(output_dir, exist_ok=True)

        # CSV文件路径 - 与pic2.py保持一致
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

        print(f"艾伦方差数据已保存到: {csv_path}")
        print(f"包含 {len(taus)} 个数据点")
        print("列格式: Tau(s), Allan_Variance(s^2), Allan_Deviation(s)")

    except Exception as e:
        print(f"保存CSV文件时发生错误: {e}")

def read_adev_data():
    """
    读取ADEV.csv文件中的Allan Deviation数据
    与pic2.py保持一致
    """
    csv_path = '../pic/pic6/ADEV.csv'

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
        print("请先运行程序生成ADEV.csv文件")
        return [], []
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return [], []

def create_adev_plot(taus, adevs):
    """
    创建ADEV图表
    参考pic2.py的艾伦方差分析图表风格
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
    output_dir = '../pic/pic6'
    os.makedirs(output_dir, exist_ok=True)

    base_filename = 'allan_deviation_pic6'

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

def analyze_data_distribution(data):
    """
    分析数据分布特征
    """
    if not data:
        return

    plot_data = data[:3600]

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
    print(f"最小值: {data_min:.2f} NS")
    print(f"最大值: {data_max:.2f} NS")
    print(f"平均值: {data_mean:.2f} NS")
    print(f"中位数: {data_median:.2f} NS")
    print(f"标准差: {data_std:.2f} NS")
    print(f"方差: {data_var:.2f}")
    print(f"第一四分位数 (Q1): {q1:.2f} NS")
    print(f"第二四分位数 (Q2/中位数): {q2:.2f} NS")
    print(f"第三四分位数 (Q3): {q3:.2f} NS")
    print(f"四分位距 (IQR): {iqr:.2f} NS")
    print(f"异常值数量: {len(outliers)}")
    print(f"异常值比例: {outlier_ratio:.2f}%")

def main():
    """
    主函数
    """
    print("艾伦方差分析绘图程序")
    print("=" * 50)

    # 读取源数据
    print("\n=== 读取时间误差数据 ===")
    source_data = read_source_data()

    if not source_data:
        print("程序终止：无法读取时间误差数据")
        return

    print(f"成功读取 {len(source_data)} 个时间误差数据点")

    # 计算艾伦方差
    print("\n=== 计算艾伦方差 ===")
    # 生成tau值（观察间隔）- 参考pic2.py的设置
    # 使用固定的观察间隔：1、2、4、8、16...到1024
    taus = []
    tau = 1
    while tau <= 1024 and tau <= len(source_data) // 2:
        taus.append(tau)
        tau *= 2

    print(f"计算 {len(taus)} 个tau点的艾伦方差")
    print(f"tau序列: {taus}")

    # 计算艾伦方差
    allan_variances = calculate_allan_variance(source_data, taus)

    # 保存艾伦方差数据到CSV
    print("\n=== 保存艾伦方差数据 ===")
    save_allan_variance_to_csv(taus, allan_variances)

    # 读取艾伦方差数据并绘图
    print("\n=== 读取ADEV数据 ===")
    taus_from_csv, adevs = read_adev_data()

    if not taus_from_csv or not adevs:
        print("程序终止：无法读取ADEV数据")
        return

    # 创建ADEV绘图
    print("\n=== 创建ADEV图表 ===")
    create_adev_plot(taus_from_csv, adevs)

    print("\n程序执行完成！")
    print("=" * 50)
    print("生成的文件:")
    print("- ADEV.csv: 艾伦方差和艾伦偏差数据")
    print("- allan_deviation_pic6.*: ADEV图表（PNG/EPS/PDF/TIF格式）")

if __name__ == "__main__":
    main()