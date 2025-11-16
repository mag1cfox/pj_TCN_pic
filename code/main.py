import csv
import os
try:
    import matplotlib.pyplot as plt
    import pandas as pd
    HAS_PLOTS = True
except ImportError:
    HAS_PLOTS = False
    print("警告：matplotlib和pandas未安装，将跳过绘图功能")

def read_csv_column():
    """
    读取Renix(1).csv文件中的E列（Current Offset (NS)）
    注意：CSV文件结构是每4行一个周期：列名行、设备1数据、设备2数据、空行
    """
    csv_path = '../Renix(1).csv'

    try:
        # 使用内置csv模块读取
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            all_rows = list(reader)

        if not all_rows:
            print("错误：CSV文件为空")
            return None, None

        # 获取列名（从第一行）
        header_row = all_rows[0]
        print("CSV文件列名：")
        for i, col in enumerate(header_row):
            print(f"列 {i+1}: {col}")

        # 获取E列名称（第5列，索引为4）
        e_column_name = header_row[4] if len(header_row) > 4 else "Unknown"
        print(f"\nE列名称: {e_column_name}")

        # 提取所有数据行，包括全局行号
        all_data = []
        for i, row in enumerate(all_rows):
            if i == 0:  # 跳过标题行
                continue
            if len(row) > 4 and row[0] and not row[0].startswith('IEEE 802.1AS Session Name'):
                all_data.append((i+1, row[4]))  # 存储全局行号和值

        print(f"\n总共找到 {len(all_data)} 行有效数据")

        return all_data, e_column_name

    except FileNotFoundError:
        print(f"错误：找不到文件 {csv_path}")
        return None, None
    except Exception as e:
        print(f"读取文件时发生错误：{e}")
        return None, None

def extract_specific_rows(all_data):
    """
    提取第3、7、11、19行等规律行的数据
    这些行对应第二个设备（Ieee8021asProtocolConfig_2）的数据
    规律：3, 7, 11, 19, 23, 27, 35, 39, 43, 51...
    """
    if not all_data:
        return [], []

    extracted_data = []
    extracted_indices = []

    # 定义要提取的行号规律（基于1的全局行索引）
    target_rows = []
    n = 3  # 起始行号
    base_increment = 4  # 基础增量
    cycle = 0  # 周期计数器

    # 生成目标行号序列
    max_possible_row = max(row[0] for row in all_data) if all_data else 0
    while n <= max_possible_row:
        target_rows.append(n)

        # 计算下一个行号：每3个周期增加额外增量8，否则增加4
        if cycle % 3 == 2:  # 第3、6、9...个周期
            n += base_increment + 4  # 8
        else:
            n += base_increment      # 4
        cycle += 1

    print(f"目标行号: {target_rows}")
    print(f"文件中最大行号: {max_possible_row}")

    # 从所有数据中提取目标行
    for row_num in target_rows:
        for global_row_num, value in all_data:
            if global_row_num == row_num:
                extracted_data.append(value)
                extracted_indices.append(row_num)
                break

    return extracted_data, extracted_indices

def save_to_csv(data, indices):
    """
    将提取的数据保存到pic_data/pic1_data.csv文件中
    只保存Current Offset (NS)的数据值，不包含序列号
    """
    if not data:
        print("没有数据需要保存")
        return

    # 创建pic_data文件夹（如果不存在）
    pic_data_dir = '../pic/pic1'
    os.makedirs(pic_data_dir, exist_ok=True)

    # 使用内置csv模块保存
    output_path = os.path.join(pic_data_dir, 'pic1_data.csv')
    with open(output_path, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file)
        writer.writerow(['Current_Offset_NS'])  # 写入标题
        for value in data:
            writer.writerow([value])

    print(f"数据已保存到: {output_path}")
    print(f"保存了 {len(data)} 条记录")

def plot_data(data, indices):
    """
    绘制折线图
    """
    if not data:
        print("没有数据可以绘制")
        return

    plt.figure(figsize=(12, 6))

    # 绘制折线图
    plt.plot(indices, data, 'b-o', linewidth=2, markersize=6)

    # 设置标题和标签
    plt.title('Current Offset (NS) - Extracted Data', fontsize=16)
    plt.xlabel('Row Index', fontsize=12)
    plt.ylabel('Current Offset (NS)', fontsize=12)

    # 设置网格
    plt.grid(True, alpha=0.3)

    # 调整布局
    plt.tight_layout()

    # 保存图片
    plot_dir = '../pic/pic1'
    os.makedirs(plot_dir, exist_ok=True)
    plot_path = os.path.join(plot_dir, 'current_offset_plot.png')
    plt.savefig(plot_path, dpi=300, bbox_inches='tight')

    # 显示图片
    plt.show()

    print(f"折线图已保存到: {plot_path}")

def main():
    """
    主函数
    """
    print("开始执行程序...")

    # 1. 读取CSV文件中的E列
    print("\n=== 步骤1: 读取CSV文件 ===")
    all_data, column_name = read_csv_column()

    if all_data is None:
        print("程序终止：无法读取数据")
        return

    print(f"成功读取数据，共 {len(all_data)} 行有效记录")

    # 2. 提取特定行的数据
    print("\n=== 步骤2: 提取特定行数据 ===")
    extracted_data, extracted_indices = extract_specific_rows(all_data)

    print(f"提取了 {len(extracted_data)} 条数据")
    print("提取的数据值:")
    for i, (idx, val) in enumerate(zip(extracted_indices, extracted_data)):
        print(f"全局行 {idx}: {val}")

    # 3. 保存数据到CSV
    print("\n=== 步骤3: 保存数据到CSV ===")
    save_to_csv(extracted_data, extracted_indices)


if __name__ == "__main__":
    main()