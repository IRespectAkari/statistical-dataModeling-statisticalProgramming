def t1():
    import pandas as pd
    import matplotlib.pyplot as plt
    import scipy.stats as st

    male = pd.Series([65, 69, 69, 66, 66, 51, 63, 46, 63, 73, 64, 61, 72, 59, 74])
    female = pd.Series([54, 68, 68, 55, 55, 55, 56, 55, 52, 56])

    t, p = st.ttest_ind(male, female, equal_var=True)
    print('Student`s t-test')
    print(f'p value = {p:.3f}')
    print(f't value = {t:.2f}')

    # 平均値と標準偏差を Series にまとめる
    means = pd.Series({'male': male.mean(), 'female': female.mean()})
    stds = pd.Series({'male': male.std(), 'female': female.std()})

    # 棒グラフの描画（yerr でエラーバー追加）
    ax = means.plot(
        kind='bar',
        yerr=stds,
        capsize=5,
        color=['steelblue', 'coral'],
        rot=0,  # X軸ラベルを横向きにする
        title=f"Mean Comparison (p = {p:.3f})",
    )
    ax.set_ylabel('Value')
    plt.tight_layout()
    plt.savefig("11th_.png", dpi=350)
    plt.show()


# t1()
"""
Student`s t-test
p value = 0.029
t value = 2.33

t値  比較するデータに意味がある差があるかどうか
p値  得られたデータの希少性。数値が小さいほどデータに差があると言える

データ自体の値が大きいと、自然とt値も大きくなりやすいことに注意
どのような値なら差があると言えるのか、そのために有意水準を決める
（一般的には\alpha = 0.05, 0.01を使う）
\alpha = 0.05と設定した場合、
...


比較する上での注意事項
3群以上のデータを比較する場合、t検定の組み合わせでも行えるが、
「「「統計学的にやってはいけない」」」
3群以上のデータを比較するなら、t検定ではなくANOVAという手法を取ること

"""


def t2():
    import scipy.stats as st

    data = {
        "A": [54, 68, 61, 49, 72, 57, 65, 60, 75, 52, 63, 58, 70, 55, 66],
        "B": [64, 55, 76, 62, 69, 58, 72, 65, 53, 70, 61, 80, 59, 67, 64],
        "C": [75, 69, 88, 73, 81, 66, 79, 85, 71, 91, 77, 64, 83, 74, 80]
    }

    group_a = data["A"]
    group_b = data["B"]
    group_c = data["C"]

    # 一元分散分析の実行
    f_stat, p_value = st.f_oneway(group_a, group_b, group_c)

    print(f"\n=== scipy.stats.f_oneway による一元分散分析 ===")
    print(f"F値: {f_stat:.4f}")
    print(f"p値: {p_value:.6f}")

    alpha = 0.05
    if p_value < alpha:
        print(f"\n→ p値({p_value:.6f}) < α({alpha})")
        print("  帰無仮説を棄却。学習方法によって試験成績に有意な差がある。")
        print("  → 次のステップ: 多重比較でどのペアに差があるか特定する")
    else:
        print(f"\n→ p値({p_value:.6f}) ≥ α({alpha})")
        print("  帰無仮説を棄却できない。学習方法による差は認められない。")


# t2()


# 失敗版！
def t3():
    import pandas as pd
    import matplotlib.pyplot as plt
    import scipy.stats as st
    import seaborn as sns

    data = {
        "book": [54, 68, 61, 49, 72, 57, 65, 60, 75, 52, 63, 58, 70, 55, 66],
        "video": [64, 55, 76, 62, 69, 58, 72, 65, 53, 70, 61, 80, 59, 67, 64],
        "ai": [75, 69, 88, 73, 81, 66, 79, 85, 71, 91, 77, 64, 83, 74, 80]
    }
    group_a = data["book"]
    group_b = data["video"]
    group_c = data["ai"]

    # DataFrameにまとめる
    # df = pd.DataFrame({
    #     "score": np.concatenate([group_a, group_b, group_c]),
    #     # "method": ["book"] * 30 + ["video"] * 30 + ["ai"] * 30
    # })
    df = pd.DataFrame(data)

    # 一元分散分析の実行
    f_stat, p_value = st.f_oneway(group_a, group_b, group_c)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # 箱ひげ図
    sns.boxplot(x="method", y="score", data=df, ax=axes[0], palette="Set2",
                order=["book", "video", "ai"])
    axes[0].set_title(f"学習方法別スコア分布\nF={f_stat:.2f}, p={p_value:.4f}", fontsize=12)
    axes[0].set_xlabel("学習方法")
    axes[0].set_ylabel("試験成績")
    axes[0].axhline(df["score"].mean(), color='red', linestyle='--', alpha=0.5, label='全体平均')
    axes[0].legend()

    # ストリッププロット + 平均値
    sns.stripplot(x="method", y="score", data=df, ax=axes[1], palette="Set2",
                  order=["book", "video", "ai"], alpha=0.6, jitter=True)

    # 各グループの平均をプロット
    means = df.groupby("method")["score"].mean()
    for i, method in enumerate(["book", "video", "ai"]):
        axes[1].hlines(means[method], i - 0.3, i + 0.3, color='red', linewidth=3)

    axes[1].set_title("個別データ点と各グループの平均（赤線）", fontsize=12)
    axes[1].set_xlabel("学習方法")
    axes[1].set_ylabel("試験成績")

    plt.tight_layout()
    plt.show()


# t3()

def t4():
    import numpy as np
    import pandas as pd
    from statsmodels.stats.multicomp import pairwise_tukeyhsd

    data = {
        "book": [54, 68, 61, 49, 72, 57, 65, 60, 75, 52, 63, 58, 70, 55, 66],
        "video": [64, 55, 76, 62, 69, 58, 72, 65, 53, 70, 61, 80, 59, 67, 64],
        "ai": [75, 69, 88, 73, 81, 66, 79, 85, 71, 91, 77, 64, 83, 74, 80]
    }
    df = pd.DataFrame({
        "score": np.concatenate([data["book"], data["video"], data["ai"]]),
        "group": ["book"] * 15 + ["video"] * 15 + ["ai"] * 15
    })

    result = pairwise_tukeyhsd(endog=df['score'], groups=df['group'], alpha=0.05)
    print(result)


# t2()
# print()
# t4()

def t5():
    import scipy.stats as st

    data = {
        "book": [54, 68, 61, 49, 72, 57, 65, 60, 75, 52, 63, 58, 70, 55, 66],
        "video": [64, 55, 76, 62, 69, 58, 72, 65, 53, 70, 61, 80, 59, 67, 64],
        "ai": [75, 69, 88, 73, 81, 66, 79, 85, 71, 91, 77, 64, 83, 74, 80]
    }

    # 一元分散分析の実行
    # https://qiita.com/aiota/items/598e0c6fb6eb456a3583#scipystatsf_oneway-%E3%81%AB%E3%82%88%E3%82%8B%E5%88%86%E6%9E%90
    f_stat, p_value = st.f_oneway(data["book"], data["video"], data["ai"])

    print(f"\n=== scipy.stats.f_oneway による一元分散分析 ===")
    print(f"F値: {f_stat:.4f}")
    print(f"p値: {p_value:.6f}")

    alpha = 0.05
    if p_value < alpha:
        print(f"\n→ p値({p_value:.6f}) < α({alpha})")
        print("  帰無仮説を棄却。学習方法によって試験成績に有意な差がある。")
        print("  → 次のステップ: 多重比較でどのペアに差があるか特定する")
    else:
        print(f"\n→ p値({p_value:.6f}) ≥ α({alpha})")
        print("  帰無仮説を棄却できない。学習方法による差は認められない。")

    print()

    # ここからTukey HSD
    # https://note.com/maru_mountain/n/n26ffa6113bfd
    import numpy as np
    import pandas as pd
    from statsmodels.stats.multicomp import pairwise_tukeyhsd

    df = pd.DataFrame({
        "score": np.concatenate([data["book"], data["video"], data["ai"]]),
        "group": ["book"] * 15 + ["video"] * 15 + ["ai"] * 15
    })

    result = pairwise_tukeyhsd(endog=df['score'], groups=df['group'], alpha=0.05)
    print(result)


t5()
