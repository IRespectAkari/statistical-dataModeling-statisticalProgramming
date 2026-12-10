# レポート課題
# 何故それをしたのか
# どんな意味があるのか
# どのような方法で行ったのか（読んだ人が再現できるレベルで詳細に書く）
# どのような結果になったのか正確に
# 何が言えるのか
# このレポートにどんな意味があったのか

# def t1():
#     import matplotlib.pyplot as plt
#     import pandas as pd
#     # import geopandas as gpd
#     import seaborn as sns
#     # import folium
#
#     df = pd.read_csv('alcohol-consumption.csv', index_col=0)
#
#     sns.heatmap(df.corr(), annot=True, vmax=1, vmin=-1, center=0, cmap="blue")
#     # heatmap(データ, annot=True, vmax=最大値, vmin=最小値, center=0)
#     # cmap="bwr"やcmap="blue"
#     # plt.savefig("10th.png", dpi=350)
#     plt.show()
#
# # t1()


def t2():
    import pandas as pd
    import plotly.express as px

    # CSVファイルの読み込み（ファイル名は適宜変更してください）
    df = pd.read_csv("alcohol-consumption.csv")

    # 世界地図の作成（例として total_consumption を色分け）
    fig = px.choropleth(
        df,
        locations="country",  # 国名の列
        locationmode="country names",  # 英語の国名でマッチング
        color="total_consumption",  # 色分けする数値の列
        hover_name="country",  # マウスオーバー時に表示する名前
        hover_data=[
            "beer_percentage",
            "wine_percentage",
            "spirits_percentage",
        ],  # 追加で表示したい情報
        color_continuous_scale=px.colors.sequential.YlOrRd,  # 色合い（黄〜赤）
        title="2016年 国別の一人当たりアルコール消費量 (WHO)",
    )

    # 地図の表示（ブラウザまたはJupyter上で開きます）
    fig.show()

    # HTMLファイルとして保存したい場合
    # fig.write_html("alcohol_map.html")


# t2()

def t3(target):
    import pandas as pd
    import plotly.express as px

    # CSVファイルの読み込み（ファイル名は適宜変更してください）
    df = pd.read_csv("alcohol-consumption.csv")

    # 世界地図の作成（例として total_consumption を色分け）
    fig = px.choropleth(
        df,
        locations="country",  # 国名の列
        locationmode="country names",  # 英語の国名でマッチング
        color=target,  # 色分けする数値の列
        hover_name="country",  # マウスオーバー時に表示する名前
        hover_data=[
            "beer_percentage",
            "wine_percentage",
            "spirits_percentage",
        ],  # 追加で表示したい情報
        color_continuous_scale=px.colors.sequential.YlOrRd,  # 色合い（黄〜赤）
        title="2016年 国別の一人当たりアルコール消費量 (WHO)",
    )

    # 地図の表示（ブラウザまたはJupyter上で開きます）
    fig.show()

    # HTMLファイルとして保存したい場合
    # fig.write_html("alcohol_map.html")


t3("total_consumption")
