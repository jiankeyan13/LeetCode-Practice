import re
import sys
import argparse

def clean_leetcode_file(input_file, output_file):
    """
    通用 LeetCode 题目清洗函数
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"错误: 找不到输入文件 '{input_file}'")
        return
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return

    cleaned_data = []
    current_title = None
    
    # 标签列表，用于在紧凑的文本中识别并添加空格
    tags_list = [
        "数组", "双指针", "排序", "哈希表", "分治", "数学", "动态规划", "贪心", 
        "计数排序", "设计", "前缀和", "栈", "字符串", "字典树", "模拟", 
        "二分查找", "滑动窗口", "并查集", "计数", "矩阵", "区间", "递归", 
        "链表", "树", "深度优先搜索", "广度优先搜索", "位运算", "二叉搜索树", 
        "二叉树", "图", "堆（优先队列）", "快速选择", "数据流", "几何", "记忆化"
    ]
    
    # 排除列表：这些词既不是题目也不是题型行
    exclude_list = [
        '题解', '简单', '中等', '困难', '双指针', '哈希表', '栈', '链表', 
        '二叉树', '二叉搜索树', '图', '字典树', '回溯', '分治', '堆', 
        '位运算', '数学', '一维动态规划', '多维动态规划', '矩阵', '区间', 
        '二分查找', 'Kadane 算法', '二叉树层次遍历'
    ]

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            i += 1
            continue
            
        # 1. 检查是否是题型行（以 # 开头）
        if line.startswith('#'):
            if current_title:
                # 提取题型内容
                match = re.match(r'#\s*\d+\s*(.*)', line)
                if match:
                    tags_raw = match.group(1)
                    tags = tags_raw
                    
                    # 在关键词前后加空格
                    for tag in tags_list:
                        tags = tags.replace(tag, f" {tag} ")
                    
                    # 清理多余空格和特殊字符（如 2+, 1+, 3+ 等）
                    tags = re.sub(r'\d+\+', '', tags)
                    
                    # 处理特定的组合词
                    tags = tags.replace("字符串 匹配", "字符串匹配")
                    tags = tags.replace("堆 （ 优先队列 ）", "堆（优先队列）")
                    
                    # 去重并保持顺序
                    words = tags.split()
                    seen = set()
                    unique_words = []
                    for w in words:
                        if w not in seen:
                            unique_words.append(w)
                            seen.add(w)
                    tags = ' '.join(unique_words)
                    
                    cleaned_data.append(f"{current_title}\n{tags}")
                    current_title = None # 处理完一组，重置题目
            i += 1
            
        # 2. 检查是否是题目行
        # 排除：在排除列表中的词、包含斜杠的分类行、题型行、空行
        elif (line not in exclude_list and 
              '/' not in line and 
              not line.startswith('#')):
            current_title = line
            i += 1
        else:
            i += 1

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n\n'.join(cleaned_data))
        print(f"清洗完成！\n输入文件: {input_file}\n输出文件: {output_file}")
    except Exception as e:
        print(f"写入文件时出错: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LeetCode 题目笔记清洗工具")
    parser.add_argument("input", help="输入的原始 Markdown 文件路径")
    parser.add_argument("-o", "--output", help="输出的清洗后的文件路径 (默认为 'cleaned_output.md')")

    args = parser.parse_args()
    
    output_path = args.output if args.output else "cleaned_output.md"
    
    clean_leetcode_file(args.input, output_path)
