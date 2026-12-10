# \zeta = 1の場合
# 分母が0になって計算できない


# 逆ラプラス変換をする前の式を使うと、すべてのパターンで計算できる（\zeta=1でも1以上でも）

# 今日は
# 噂の拡散モデル
# 噂の広がり方を、知っている割合・広がる割合・1時間に何回会うか、で計算する

# \frac{dx}{dt} = n a x(1 - x)
# x: 噂を知ってる人の割合
# a: 噂を話す平均確率
# n: 1人当たり1時間で会う人数の平均

# 応用
# 発展させるとSNSでの情報拡散モデルになる
# 発展させると感染症の拡散モデルになる
# ソフトウェア開発のバグ発見の検出予測

def t1():
    import numpy as np
    import matplotlib.pyplot as plt

    n = 5
    alpha = 0.5
    A = 5000

    t = np.linspace(0, 10, 1000)

    y = 1 / (1 + A * np.exp(-n * alpha * t))

    plt.plot(t, y)
    plt.grid(color='k', linestyle='dotted', linewidth=1)
    plt.xlabel('Time(h)')
    plt.ylabel('Rate of diffusion')
    plt.xlim([0, 7])
    plt.savefig('10th_1.png', dpi=350)
    plt.show()


# t1()

def t2():
    import numpy as np
    import matplotlib.pyplot as plt

    n_1 = 5
    alpha_1 = 0.5

    n_2 = 10
    alpha_2 = 0.5

    A = 5000

    t = np.linspace(0, 10, 1000)

    y_1 = 1 / (1 + A * np.exp(-n_1 * alpha_1 * t))
    y_2 = 1 / (1 + A * np.exp(-n_2 * alpha_2 * t))

    plt.plot(t, y_1, '-r', label='n='+str(n_1)+', alpha='+str(alpha_1))
    plt.plot(t, y_2, '-b', label='n='+str(n_2)+', alpha='+str(alpha_2))
    plt.grid(color='k', linestyle='dotted', linewidth=1)
    plt.xlabel('Time(h)')
    plt.ylabel('Rate of diffusion')
    plt.xlim([0, 7])
    plt.legend()
    plt.savefig('10th_2.png', dpi=350)
    plt.show()


t2()