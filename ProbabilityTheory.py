# ============================================
# 用神经网络输出概率分布
# ============================================

import numpy as np

def softmax(x):
    """Softmax 函数：把任意实数转换成概率分布
    输出所有值的和为 1，每个值在 [0, 1] 之间
    """
    # 减去最大值防止数值溢出
    exp_x = np.exp(x - np.max(x))
    return exp_x / np.sum(exp_x)

# 假设神经网络最后一层输出了 3 个"分数"（logits）
# 分别对应"猫"、"狗"、"鸟"
logits = np.array([2.0, 1.0, 0.5])
print(f"神经网络输出（logits）：{logits}")

# 用 Softmax 转换成概率
probabilities = softmax(logits)
print(f"概率分布：{probabilities}")
print(f"概率和：{np.sum(probabilities)}")

# 解读：
# P(猫|输入图片) ≈ 0.67
# P(狗|输入图片) ≈ 0.24
# P(鸟|输入图片) ≈ 0.09
print("\n类别概率：")
print(f"  猫: {probabilities[0]:.2%}")
print(f"  狗: {probabilities[1]:.2%}")
print(f"  鸟: {probabilities[2]:.2%}")