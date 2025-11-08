import os

PROJECT_NAME = ""
SOLUTIONS_DIR = os.path.join(PROJECT_NAME, "solutions")

# 手动映射：中文标题 → (题号, 英文题名)
# 来源：https://leetcode.cn/studyplan/top-interview-150/
title_to_info = {
    # === 1. 数组 / 字符串 ===
    "合并两个有序数组": (88, "merge_sorted_array"),
    "移除元素": (27, "remove_element"),
    "删除有序数组中的重复项": (26, "remove_duplicates_from_sorted_array"),
    "删除有序数组中的重复项 II": (80, "remove_duplicates_from_sorted_array_ii"),
    "多数元素": (169, "majority_element"),
    "轮转数组": (189, "rotate_array"),
    "买卖股票的最佳时机": (121, "best_time_to_buy_and_sell_stock"),
    "买卖股票的最佳时机 II": (122, "best_time_to_buy_and_sell_stock_ii"),
    "跳跃游戏": (55, "jump_game"),
    "跳跃游戏 II": (45, "jump_game_ii"),
    "H 指数": (274, "h_index"),
    "O(1) 时间插入、删除和获取随机元素": (380, "insert_delete_getrandom_o1"),
    "除自身以外数组的乘积": (238, "product_of_array_except_self"),
    "加油站": (134, "gas_station"),
    "分发糖果": (135, "candy"),
    "接雨水": (42, "trapping_rain_water"),
    "罗马数字转整数": (13, "roman_to_integer"),
    "整数转罗马数字": (12, "integer_to_roman"),
    "最后一个单词的长度": (58, "length_of_last_word"),
    "最长公共前缀": (14, "longest_common_prefix"),
    "反转字符串中的单词": (151, "reverse_words_in_a_string"),
    "Z 字形变换": (6, "zigzag_conversion"),
    "找出字符串中第一个匹配项的下标": (28, "find_the_index_of_the_first_occurrence_in_a_string"),
    "文本左右对齐": (68, "text_justification"),

    # === 2. 双指针 ===
    "验证回文串": (125, "valid_palindrome"),
    "判断子序列": (392, "is_subsequence"),
    "两数之和 II - 输入有序数组": (167, "two_sum_ii_input_array_is_sorted"),
    "盛最多水的容器": (11, "container_with_most_water"),
    "三数之和": (15, "three_sum"),

    # === 3. 滑动窗口 ===
    "长度最小的子数组": (209, "minimum_size_subarray_sum"),
    "无重复字符的最长子串": (3, "longest_substring_without_repeating_characters"),
    "串联所有单词的子串": (30, "substring_with_concatenation_of_all_words"),
    "最小覆盖子串": (76, "minimum_window_substring"),

    # === 4. 矩阵 ===
    "有效的数独": (36, "valid_sudoku"),
    "螺旋矩阵": (54, "spiral_matrix"),
    "旋转图像": (48, "rotate_image"),
    "矩阵置零": (73, "set_matrix_zeroes"),
    "生命游戏": (289, "game_of_life"),

    # === 5. 哈希表 ===
    "赎金信": (383, "ransom_note"),
    "同构字符串": (205, "isomorphic_strings"),
    "单词规律": (290, "word_pattern"),
    "有效的字母异位词": (242, "valid_anagram"),
    "字母异位词分组": (49, "group_anagrams"),
    "两数之和": (1, "two_sum"),
    "快乐数": (202, "happy_number"),
    "存在重复元素 II": (219, "contains_duplicate_ii"),
    "最长连续序列": (128, "longest_consecutive_sequence"),

    # === 6. 区间 ===
    "汇总区间": (228, "summary_ranges"),
    "合并区间": (56, "merge_intervals"),
    "插入区间": (57, "insert_interval"),
    "用最少数量的箭引爆气球": (452, "minimum_number_of_arrows_to_burst_balloons"),

    # === 7. 栈 ===
    "有效的括号": (20, "valid_parentheses"),
    "简化路径": (71, "simplify_path"),
    "最小栈": (155, "min_stack"),
    "逆波兰表达式求值": (150, "evaluate_reverse_polish_notation"),
    "基本计算器": (224, "basic_calculator"),

    # === 8. 链表 ===
    "环形链表": (141, "linked_list_cycle"),
    "两数相加": (2, "add_two_numbers"),
    "合并两个有序链表": (21, "merge_two_sorted_lists"),
    "随机链表的复制": (138, "copy_list_with_random_pointer"),
    "反转链表 II": (92, "reverse_linked_list_ii"),
    "K 个一组翻转链表": (25, "reverse_nodes_in_k_group"),
    "删除链表的倒数第 N 个结点": (19, "remove_nth_node_from_end_of_list"),
    "删除排序链表中的重复元素 II": (82, "remove_duplicates_from_sorted_list_ii"),
    "旋转链表": (61, "rotate_list"),
    "分隔链表": (86, "partition_list"),
    "LRU 缓存": (146, "lru_cache"),

    # === 9. 二叉树 ===
    "二叉树的最大深度": (104, "maximum_depth_of_binary_tree"),
    "相同的树": (100, "same_tree"),
    "翻转二叉树": (226, "invert_binary_tree"),
    "对称二叉树": (101, "symmetric_tree"),
    "从前序与中序遍历序列构造二叉树": (105, "construct_binary_tree_from_preorder_and_inorder_traversal"),
    "从中序与后序遍历序列构造二叉树": (106, "construct_binary_tree_from_inorder_and_postorder_traversal"),
    "填充每个节点的下一个右侧节点指针 II": (117, "populating_next_right_pointers_in_each_node_ii"),
    "二叉树展开为链表": (114, "flatten_binary_tree_to_linked_list"),
    "路径总和": (112, "path_sum"),
    "求根节点到叶节点数字之和": (129, "sum_root_to_leaf_numbers"),
    "二叉树中的最大路径和": (124, "binary_tree_maximum_path_sum"),
    "二叉搜索树迭代器": (173, "binary_search_tree_iterator"),
    "完全二叉树的节点个数": (222, "count_complete_tree_nodes"),
    "二叉树的最近公共祖先": (236, "lowest_common_ancestor_of_a_binary_tree"),

    # === 10. 二叉树层次遍历 ===
    "二叉树的右视图": (199, "binary_tree_right_side_view"),
    "二叉树的层平均值": (637, "average_of_levels_in_binary_tree"),
    "二叉树的层序遍历": (102, "binary_tree_level_order_traversal"),
    "二叉树的锯齿形层序遍历": (103, "binary_tree_zigzag_level_order_traversal"),

    # === 11. 二叉搜索树 ===
    "二叉搜索树的最小绝对差": (530, "minimum_absolute_difference_in_bst"),
    "二叉搜索树中第 K 小的元素": (230, "kth_smallest_element_in_a_bst"),
    "验证二叉搜索树": (98, "validate_binary_search_tree"),

    # === 12. 图 ===
    "岛屿数量": (200, "number_of_islands"),
    "被围绕的区域": (130, "surrounded_regions"),
    "克隆图": (133, "clone_graph"),
    "除法求值": (399, "evaluate_division"),
    "课程表": (207, "course_schedule"),
    "课程表 II": (210, "course_schedule_ii"),

    # === 13. 图的广度优先搜索 ===
    "蛇梯棋": (909, "snakes_and_ladders"),
    "最小基因变化": (32, "minimum_genetic_mutation"),
    "单词接龙": (127, "word_ladder"),

    # === 14. 字典树 ===
    "实现 Trie (前缀树)": (208, "implement_trie_prefix_tree"),
    "添加与搜索单词 - 数据结构设计": (211, "design_add_and_search_words_data_structure"),
    "单词搜索 II": (212, "word_search_ii"),

    # === 15. 回溯 ===
    "电话号码的字母组合": (17, "letter_combinations_of_a_phone_number"),
    "组合": (77, "combinations"),
    "全排列": (46, "permutations"),
    "组合总和": (39, "combination_sum"),
    "N 皇后 II": (52, "n_queens_ii"),
    "括号生成": (22, "generate_parentheses"),
    "单词搜索": (79, "word_search"),

    # === 16. 分治 ===
    "将有序数组转换为二叉搜索树": (108, "convert_sorted_array_to_binary_search_tree"),
    "排序链表": (148, "sort_list"),
    "建立四叉树": (427, "construct_quad_tree"),
    "合并 K 个升序链表": (23, "merge_k_sorted_lists"),

    # === 17. Kadane 算法 ===
    "最大子数组和": (53, "maximum_subarray"),
    "环形子数组的最大和": (918, "maximum_sum_circular_subarray"),

    # === 18. 二分查找 ===
    "搜索插入位置": (35, "search_insert_position"),
    "搜索二维矩阵": (74, "search_a_2d_matrix"),
    "寻找峰值": (162, "find_peak_element"),
    "搜索旋转排序数组": (33, "search_in_rotated_sorted_array"),
    "在排序数组中查找元素的第一个和最后一个位置": (34, "find_first_and_last_position_of_element_in_sorted_array"),
    "寻找旋转排序数组中的最小值": (153, "find_minimum_in_rotated_sorted_array"),
    "寻找两个正序数组的中位数": (4, "median_of_two_sorted_arrays"),

    # === 19. 堆 ===
    "数组中的第K个最大元素": (215, "kth_largest_element_in_an_array"),
    "IPO": (502, "ipo"),
    "查找和最小的 K 对数字": (373, "find_k_pairs_with_smallest_sums"),
    "数据流的中位数": (295, "find_median_from_data_stream"),

    # === 20. 位运算 ===
    "二进制求和": (67, "add_binary"),
    "颠倒二进制位": (190, "reverse_bits"),
    "位1的个数": (191, "number_of_1_bits"),
    "只出现一次的数字": (136, "single_number"),
    "只出现一次的数字 II": (137, "single_number_ii"),
    "数字范围按位与": (201, "bitwise_and_of_numbers_range"),

    # === 21. 数学 ===
    "回文数": (9, "palindrome_number"),
    "加一": (66, "plus_one"),
    "阶乘后的零": (172, "factorial_trailing_zeroes"),
    "x 的平方根": (69, "sqrtx"),
    "Pow(x, n)": (50, "powx_n"),
    "直线上最多的点数": (149, "max_points_on_a_line"),

    # === 22. 一维动态规划 ===
    "爬楼梯": (70, "climbing_stairs"),
    "打家劫舍": (198, "house_robber"),
    "单词拆分": (139, "word_break"),
    "零钱兑换": (322, "coin_change"),
    "最长递增子序列": (300, "longest_increasing_subsequence"),

    # === 23. 多维动态规划 ===
    "三角形最小路径和": (120, "triangle"),
    "最小路径和": (64, "minimum_path_sum"),
    "不同路径 II": (63, "unique_paths_ii"),
    "最长回文子串": (5, "longest_palindromic_substring"),
    "交错字符串": (97, "interleaving_string"),
    "编辑距离": (72, "edit_distance"),
    "买卖股票的最佳时机 III": (123, "best_time_to_buy_and_sell_stock_iii"),
    "买卖股票的最佳时机 IV": (188, "best_time_to_buy_and_sell_stock_iv"),
    "最大正方形": (221, " maximal_square"),
}

# 按你提供的顺序定义模块和题目
modules = [
    ("01_array_and_string", [
        "合并两个有序数组",
        "移除元素",
        "删除有序数组中的重复项",
        "删除有序数组中的重复项 II",
        "多数元素",
        "轮转数组",
        "买卖股票的最佳时机",
        "买卖股票的最佳时机 II",
        "跳跃游戏",
        "跳跃游戏 II",
        "H 指数",
        "O(1) 时间插入、删除和获取随机元素",
        "除自身以外数组的乘积",
        "加油站",
        "分发糖果",
        "接雨水",
        "罗马数字转整数",
        "整数转罗马数字",
        "最后一个单词的长度",
        "最长公共前缀",
        "反转字符串中的单词",
        "Z 字形变换",
        "找出字符串中第一个匹配项的下标",
        "文本左右对齐",
    ]),
    ("02_two_pointers", [
        "验证回文串",
        "判断子序列",
        "两数之和 II - 输入有序数组",
        "盛最多水的容器",
        "三数之和",
    ]),
    ("03_sliding_window", [
        "长度最小的子数组",
        "无重复字符的最长子串",
        "串联所有单词的子串",
        "最小覆盖子串",
    ]),
    ("04_matrix", [
        "有效的数独",
        "螺旋矩阵",
        "旋转图像",
        "矩阵置零",
        "生命游戏",
    ]),
    ("05_hash", [
        "赎金信",
        "同构字符串",
        "单词规律",
        "有效的字母异位词",
        "字母异位词分组",
        "两数之和",
        "快乐数",
        "存在重复元素 II",
        "最长连续序列",
    ]),
    ("06_interval", [
        "汇总区间",
        "合并区间",
        "插入区间",
        "用最少数量的箭引爆气球",
    ]),
    ("07_stack", [
        "有效的括号",
        "简化路径",
        "最小栈",
        "逆波兰表达式求值",
        "基本计算器",
    ]),
    ("08_linkedlist", [
        "环形链表",
        "两数相加",
        "合并两个有序链表",
        "随机链表的复制",
        "反转链表 II",
        "K 个一组翻转链表",
        "删除链表的倒数第 N 个结点",
        "删除排序链表中的重复元素 II",
        "旋转链表",
        "分隔链表",
        "LRU 缓存",
    ]),
    ("09_binary_tree", [
        "二叉树的最大深度",
        "相同的树",
        "翻转二叉树",
        "对称二叉树",
        "从前序与中序遍历序列构造二叉树",
        "从中序与后序遍历序列构造二叉树",
        "填充每个节点的下一个右侧节点指针 II",
        "二叉树展开为链表",
        "路径总和",
        "求根节点到叶节点数字之和",
        "二叉树中的最大路径和",
        "二叉搜索树迭代器",
        "完全二叉树的节点个数",
        "二叉树的最近公共祖先",
    ]),
    ("10_binary_tree_level_order", [
        "二叉树的右视图",
        "二叉树的层平均值",
        "二叉树的层序遍历",
        "二叉树的锯齿形层序遍历",
    ]),
    ("11_binary_search_tree", [
        "二叉搜索树的最小绝对差",
        "二叉搜索树中第 K 小的元素",
        "验证二叉搜索树",
    ]),
    ("12_graph", [
        "岛屿数量",
        "被围绕的区域",
        "克隆图",
        "除法求值",
        "课程表",
        "课程表 II",
    ]),
    ("13_graph_bfs", [
        "蛇梯棋",
        "最小基因变化",
        "单词接龙",
    ]),
    ("14_trie", [
        "实现 Trie (前缀树)",
        "添加与搜索单词 - 数据结构设计",
        "单词搜索 II",
    ]),
    ("15_backtracking", [
        "电话号码的字母组合",
        "组合",
        "全排列",
        "组合总和",
        "N 皇后 II",
        "括号生成",
        "单词搜索",
    ]),
    ("16_divide_and_conquer", [
        "将有序数组转换为二叉搜索树",
        "排序链表",
        "建立四叉树",
        "合并 K 个升序链表",
    ]),
    ("17_kadane", [
        "最大子数组和",
        "环形子数组的最大和",
    ]),
    ("18_binary_search", [
        "搜索插入位置",
        "搜索二维矩阵",
        "寻找峰值",
        "搜索旋转排序数组",
        "在排序数组中查找元素的第一个和最后一个位置",
        "寻找旋转排序数组中的最小值",
        "寻找两个正序数组的中位数",
    ]),
    ("19_heap", [
        "数组中的第K个最大元素",
        "IPO",
        "查找和最小的 K 对数字",
        "数据流的中位数",
    ]),
    ("20_bit_manipulation", [
        "二进制求和",
        "颠倒二进制位",
        "位1的个数",
        "只出现一次的数字",
        "只出现一次的数字 II",
        "数字范围按位与",
    ]),
    ("21_math", [
        "回文数",
        "加一",
        "阶乘后的零",
        "x 的平方根",
        "Pow(x, n)",
        "直线上最多的点数",
    ]),
    ("22_dp_1d", [
        "爬楼梯",
        "打家劫舍",
        "单词拆分",
        "零钱兑换",
        "最长递增子序列",
    ]),
    ("23_dp_2d", [
        "三角形最小路径和",
        "最小路径和",
        "不同路径 II",
        "最长回文子串",
        "交错字符串",
        "编辑距离",
        "买卖股票的最佳时机 III",
        "买卖股票的最佳时机 IV",
        "最大正方形",
    ]),
]

def generate_file_content(number, slug, module_name, cn_title):
    return f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LeetCode {number}: {cn_title}
https://leetcode.cn/problems/{slug}/

所属模块: {module_name}
"""

from typing import List

# TODO: 实现解法
def solution():
    pass

if __name__ == "__main__":
    print("TODO: 添加测试用例")
'''

def main():
    os.makedirs(SOLUTIONS_DIR, exist_ok=True)
    total = 0

    for module_id, (module_name, cn_titles) in enumerate(modules, start=1):
        module_path = os.path.join(SOLUTIONS_DIR, module_name)
        os.makedirs(module_path, exist_ok=True)
        print(f"📁 创建模块: {module_name}")

        for idx, cn_title in enumerate(cn_titles, start=1):
            if cn_title not in title_to_info:
                print(f"❌ 题目未映射: {cn_title}")
                continue
            number, slug = title_to_info[cn_title]
            filename = f"{idx:02d}_{slug}_{number}.py"
            filepath = os.path.join(module_path, filename)

            if os.path.exists(filepath):
                print(f"⚠️  已存在，跳过: {filename}")
                continue

            content = generate_file_content(number, slug, module_name, cn_title)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"✅ 创建: {filename}")
            total += 1

    print(f"\n🎉 总计创建 {total} 个题目文件！")
    print(f"项目根目录: ./{PROJECT_NAME}")

if __name__ == "__main__":
    main()