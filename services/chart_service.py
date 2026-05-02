import matplotlib.pyplot as plt

def draw_chart(df):
    if df.empty:
        return None

    plt.figure()
    df.plot(kind='bar')

    path = "chart.png"
    plt.savefig(path)
    return path