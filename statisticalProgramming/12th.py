# 多重比較で偶然の有意が増える
# 有意水準 \alpha = 0.05 を m回 繰り返すと、少なくとも1回は擬陽性が出る確率
# FWER = 1 - (1 - \alpha) ^ m
# 3群（ペア比較3回）の時、1 - (0.95)^3 = 0.143 = 14.3%
# 5群（ペア比較5回）の時、1 - (0.95)^5 = 約0.40 = 40%！

# ANOVAを適用するための前提条件
# 独立性　：　各群の観測は独立（対応なし）
# 正規性　：　各群の誤差が概ね正規分布
# 等分散性：　各群の分散が大きく違わない
#
# 等分散性が怪しい・群サイズが違う場合、Welch ANOVA や Games-Howell を検討

# 実務でのチェック
# 箱ひげ図 + 散布図 を目視判断
# 極端な外れ値が無いか
# 必要なら Levene検定 など
#
# ～～は、中央値を基準とした外れ値の見方
#
# ANOVAで見るのは平均値だから、平均値を基準にして外れ値が無いかを
# 外れ値があると正規分布がなだらかになる -> お隣さんと引っかかりやすくなる（？）

def t1():
    import numpy as np
    import scipy.stats as st

    # データ準備
    A = np.array([10, 12, 9, 11, 10, 13, 8, 11])
    B = np.array([11, 8, 7, 10, 9, 8, 13, 9])
    C = np.array([15, 14, 16, 15, 13, 17, 14, 16])

    # ANOVA実行
    F, p = st.f_oneway(A, B, C)

    print(f"F = {F:.2f}")
    print(f"p = {p:.6f}")
    # p < 0.05 ならば、「少なくとも1群の平均が異なる」と判断します
    if p < 0.05:
        print(f"p < 0.05 なので、A, B, C の少なくとも1群の平均が異なる")


# t1()


# :
# ANOVA:全体検定
# :

# 有意だったら：post-hoc（多重比較）
# ANOVAは「差があるか」まで。どの群同士が違うかは追加で調べる必要がある
def t2():
    import numpy as np
    import pandas as pd
    from statsmodels.stats.multicomp import pairwise_tukeyhsd

    # データ準備
    A = np.array([10, 12, 9, 11, 10, 13, 8, 11])
    B = np.array([11, 8, 7, 10, 9, 8, 13, 9])
    C = np.array([15, 14, 16, 15, 13, 17, 14, 16])

    # DataFrame作成（A, B, C 結合）
    df = pd.DataFrame({
        "group": ["A"] * len(A) + ["B"] * len(B) + ["C"] * len(C),
        "value": list(A) + list(B) + list(C),
    })

    # Tukey HSD 実行
    res = pairwise_tukeyhsd(
        endog=df["value"],
        groups=df["group"],
        alpha=0.05,
    )

    print(res)
    # p-adj は p-value（？）
    # 0.001までしか出ないから、引数をカスタムする必要がある（なぜだか 0.0001 まで出てるけど…）
    # reject は、対立仮説のことを指していて、有意差があるかを言っている
    # 左上の「FWER=0.05」は、「補正を掛けたうえでしてます」という表示らしい

    # 結果を表（DataFrame）に変換
    result_df = pd.DataFrame(
        data=res._results_table.data[1:],
        columns=res._results_table.data[0]
    )

    # 小数点以下10桁まで表示する設定（指数表記を避ける場合）
    pd.options.display.float_format = '{:.10f}'.format
    print(result_df)


t2()
