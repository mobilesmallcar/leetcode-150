# 动态规划学习总结

> 作者：XZ1R8HA021872  
> 完成时间：2025年11月25日  
> 已刷题目：LeetCode 416, 494, 322, 518, 1143, 121–123, 70, 198, 213, 53

---

## 一、动态规划核心思想

动态规划通过 **「状态定义」+「状态转移」+「边界初始化」** 三要素，将复杂问题分解为重叠子问题，避免重复计算。

- **最优子结构**：全局最优解包含子问题最优解  
- **无后效性**：当前状态只与之前状态有关，与未来无关  
- **重叠子问题**：子问题被多次调用，适合记忆化/DP 表

---

## 二、题目分类与状态设计归纳

### 1. **0-1 背包类问题**（物品只能选一次）

| 题号 | 题目 | 状态定义 | 转移方程 | 维度 |
|------|------|--------|--------|------|
| 416 | [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | `dp[i][j]`：前 `i` 个数能否凑出和 `j` | `dp[i][j] = dp[i-1][j] or dp[i-1][j-nums[i-1]]` | 二维 → 一维优化 |
| 494 | [目标和](https://leetcode.cn/problems/target-sum/) | 转化为：找子集和 = `(sum + target) / 2` | 同 416 | 一维背包 |
| 322 | [零钱兑换](https://leetcode.cn/problems/coin-change/) | `dp[j]`：凑出金额 `j` 所需最少硬币数 | `dp[j] = min(dp[j], dp[j - coin] + 1)` | 一维，**求最小值** |
| 518 | [零钱兑换 II](https://leetcode.cn/problems/coin-change-ii/) | `dp[j]`：凑出金额 `j` 的方案数 | `dp[j] += dp[j - coin]` | 一维，**求方案数** |

> 💡 **关键区别**：
> - **0-1 背包**：外层遍历物品，内层**倒序**遍历容量（防重复使用）
> - **完全背包**（322, 518）：内层**正序**遍历容量（可重复使用）

---

### 2. **线性 DP（序列型）**

| 题号 | 题目 | 状态定义 | 转移逻辑 |
|------|------|--------|--------|
| 53 | [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) | `dp[i]`：以 `nums[i]` 结尾的最大子数组和 | `dp[i] = max(nums[i], dp[i-1] + nums[i])` |
| 70 | [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) | `dp[i]`：到第 `i` 阶的方法数 | `dp[i] = dp[i-1] + dp[i-2]`（斐波那契） |
| 198 | [打家劫舍](https://leetcode.cn/problems/house-robber/) | `dp[i]`：前 `i` 户能偷的最大金额 | `dp[i] = max(dp[i-1], dp[i-2] + nums[i-1])` |
| 213 | [打家劫舍 II](https://leetcode.cn/problems/house-robber-ii/) | **环形结构**：拆成 [0,n-2] 和 [1,n-1] 两次线性 DP | 分情况处理首尾不能同时选 |

---

### 3. **股票买卖系列（状态机 DP）**

| 题号 | 题目 | 状态设计 | 特点 |
|------|------|--------|------|
| 121 | [买卖股票 I](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | `dp[i][0/1]`：第 `i` 天持有/不持有 | **只能交易一次**：初始化 `dp[0][1] = -prices[0]` |
| 122 | [买卖股票 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/) | 同上 | **无限次交易**：`dp[i][1] = max(dp[i-1][1], dp[i-1][0] - prices[i])` |
| 123 | [买卖股票 III](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii/) | `dp[i][k][0/1]`，`k=0,1,2` | **最多两次交易**：需记录交易次数 |

> ✨ **状态机通用模板**：
> ```python
> dp[i][k][0] = max(dp[i-1][k][0], dp[i-1][k][1] + prices[i])   # 卖
> dp[i][k][1] = max(dp[i-1][k][1], dp[i-1][k-1][0] - prices[i]) # 买
> ```

---

### 4. **二维 DP（双序列）**

| 题号 | 题目 | 状态定义 | 转移方程 |
|------|------|--------|--------|
| 1143 | [最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) | `dp[i][j]`：`text1[:i]` 与 `text2[:j]` 的 LCS 长度 | ```if t1[i-1]==t2[j-1]: dp[i][j]=dp[i-1][j-1]+1<br>else: dp[i][j]=max(dp[i-1][j], dp[i][j-1])``` |

---

## 三、DP 问题解题模板

```python
# 1. 定义状态：明确 dp[i] 或 dp[i][j] 的含义
# 2. 初始化：处理边界（如 dp[0], dp[1], 第一行/列）
# 3. 状态转移：写出递推公式
# 4. 遍历顺序：正序/倒序？行优先/列优先？
# 5. 空间优化：是否可滚动数组？（如背包问题）