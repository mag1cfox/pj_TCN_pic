"""
**************************************
*  @Author  ：   mag1cfox
*  @Time    ：   2025/01/26
*  @Project :   data
*  @Description :   数据预处理 - 计算并保存jitter数据
*  @FileName:   pic4_preprocess.py
**************************************
"""

import csv
import os

def extract_and_save_data_from_1024():
    """
    从1024-delay.csv文件中提取第二列数据并保存到pic4_new文件夹
    保留原始小数位数，第二列列名为delay_us
    """
    source_path = '../pic3/1024-delay.csv'
    output_path = 'delay_data.csv'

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
                    # 提取第二列的数值数据
                    value = float(row[1])
                    # 保留原始精度，不进行舍入
                    delay_data.append(value)
                except ValueError:
                    print(f"警告：无法转换数据 '{row[1]}' 为数字，跳过")
                    continue

        print(f"成功提取 {len(delay_data)} 个时延数据点")

        # 保存为新的CSV文件
        with open(output_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            # 写入标题行
            writer.writerow(['序号', 'delay_us'])
            # 写入数据行，第一列是序号，第二列是delay_us（保留原始精度）
            for i, delay in enumerate(delay_data, 1):
                writer.writerow([i, delay])

        print(f"时延数据已保存到: {output_path}")
        return delay_data

    except FileNotFoundError:
        print(f"错误：找不到文件 {source_path}")
        return []
    except Exception as e:
        print(f"处理数据时发生错误：{e}")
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

    print(f"成功计算 {len(jitter1)} 个jitter1数据点")
    print(f"平均值: {mean_delay:.3f} μs")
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

    print(f"成功计算 {len(jitter2)} 个jitter2数据点")
    print(f"最小时延: {min_delay:.3f} μs")
    return jitter2

def save_jitter_data(jitter1, jitter2):
    """
    保存jitter1和jitter2数据到CSV文件，保留原始精度
    """
    try:
        output_dir = ''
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

        print(f"\n[OK] jitter1数据已保存到: {jitter1_path}")
        print(f"[OK] jitter2数据已保存到: {jitter2_path}")
        return True

    except Exception as e:
        print(f"保存jitter数据时发生错误：{e}")
        return False

def main():
    """
    主函数
    """
    print("=" * 60)
    print("Pic4 数据预处理程序")
    print("=" * 60)

    # 步骤1: 提取时延数据
    print("\n=== 步骤1: 提取时延数据 ===")
    delay_data = extract_and_save_data_from_1024()

    if not delay_data:
        print("\n[ERROR] 数据预处理失败！")
        return

    # 步骤2: 计算jitter1和jitter2
    print("\n=== 步骤2: 计算jitter数据 ===")
    jitter1 = calculate_jitter1(delay_data)
    jitter2 = calculate_jitter2(delay_data)

    # 步骤3: 保存jitter数据
    print("\n=== 步骤3: 保存jitter数据 ===")
    success = save_jitter_data(jitter1, jitter2)

    if success:
        print("\n" + "=" * 60)
        print("[OK] 数据预处理完成！")
        print("  现在可以运行以下绘图程序:")
        print("  - pic4_new_jitter1.py  (jitter1时序图)")
        print("  - pic4_new_jitter2.py  (jitter2时序图)")
        print("  - pic4_new_pdf.py      (jitter1概率分布图)")
        print("=" * 60)
    else:
        print("\n[ERROR] 数据预处理失败！")

if __name__ == "__main__":
    main()
