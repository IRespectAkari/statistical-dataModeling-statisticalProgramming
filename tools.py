def t1():
    import matplotlib.pyplot as plt
    import pandas as pd
    import scipy.stats as st

    male = pd.Series(
        [65, 69, 69, 66, 66, 51, 63, 46, 63, 73, 64, 61, 72, 59, 74]
    )
    female = pd.Series([54, 68, 68, 55, 55, 55, 56, 55, 52, 56])

    t, p = st.ttest_ind(male, female, equal_var=True)
    print("Student's t-test")
    print(f'p value = {p:.3f}')
    print(f't value = {t:.2f}')

    means = pd.Series({'Male': male.mean(), 'Female': female.mean()})
    # 画像のエラーバーの長さに近い標準誤差(sem)を使用（標準偏差なら .std() に変更）
    errs = pd.Series({'Male': male.sem(), 'Female': female.sem()})

    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    means.plot(
        kind='bar',
        yerr=errs,
        capsize=5,
        width=0.75,
        color=['blue', 'red'],
        rot=0,
        ax=ax,
    )

    # p値に応じた記号と右下テキストの判定
    if p < 0.01:
        sig = '**'
        note = '** : p<0.01'
    elif p < 0.05:
        sig = '*'
        note = '* : p<0.05'
    else:
        sig = 'n.s.'
        note = f'n.s. (p={p:.3f})'

    # --- ワ冠（有意差ブラケット）の描画 ---
    y_max = (means + errs).max()
    y = y_max + 2.5  # ワ冠の足の先端の高さ
    h = 4.5  # 縦線の長さ

    ax.plot([0, 0, 1, 1], [y, y + h, y + h, y], lw=2.5, color='black')

    # ワ冠の上にはアスタリスクのみ配置
    ax.text(
        0.5,
        y + h + 0.5,
        sig,
        ha='center',
        va='bottom',
        fontsize=15,
        fontweight='bold',
    )

    # --- 右下に「* : p<0.05」などを表示 ---
    # transform=ax.transAxes により、グラフ枠の右下(1.0, 0.0)を基準に配置
    ax.text(
        1.0,
        -0.13,
        note,
        transform=ax.transAxes,
        ha='right',
        va='top',
        fontsize=12,
        fontweight='bold',
    )

    # 軸とフォントの調整
    ax.set_ylim(0, 80)
    ax.set_ylabel('Weight(kg)', fontsize=12, fontweight='bold')
    ax.tick_params(axis='x', labelsize=12)
    for label in ax.get_xticklabels():
        label.set_fontweight('bold')

    plt.tight_layout()
    plt.show()

t1()