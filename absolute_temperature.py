# 絶対温度の概念を理解するためのコード
# 逆温度（beta）を変化させることで、エネルギー準位の確率分布がどのように変化するかを視覚化

'''
Partition functionをはしご型の1/(1 - exp(-beta*energy))で計算すると
基底状態のところでProbabilityが0になってしまうため、Partition functionは
単純にBoltzmann factorの総和で計算することにした。
'''

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -----------------------------
# パラメータ設定
# -----------------------------

energy_levels = np.arange(0, 10)          # エネルギー準位
betas = np.linspace(3.0, 0.05, 120)        # 逆温度betaの変化

cmap = plt.get_cmap('brg')  # カラーマップの選択
colors = [cmap(i) for i in np.linspace(0, 1, 2*len(betas))]
colors = colors[:len(betas)]

# -----------------------------
# 図の初期化
# -----------------------------

fig = plt.figure(figsize=(8,5), tight_layout=True) 
ax = fig.add_subplot(111)

beta0 = betas[0]
color0 = colors[0]
Boltzmann_factor = np.exp(-beta0 * energy_levels)   # ボルツマン因子
partition_function = np.sum(Boltzmann_factor)       # 分配関数 
probability = Boltzmann_factor / partition_function # 各エネルギー準位

title = ax.set_title(rf"Boltzmann Distribution ($\beta={beta0:.2f}$)")  # タイトル
ax.set_xlabel("Probability")
ax.set_ylabel("Energy Levels")
ax.grid()
ax.set_axisbelow(True)
ax.set_xlim(0, 1)  # x軸の範囲を固定
ax.set_ylim(-0.5, energy_levels.max() + 0.5)
ax.set_yticks(energy_levels)

bars = ax.barh(energy_levels, probability, color=color0, align="center") # 中央寄せで棒グラフ作成

# -----------------------------
# 更新関数
# -----------------------------

def update(frame):
    beta = betas[frame]
    Boltzmann_factor = np.exp(-beta * energy_levels)
    partition_function = np.sum(Boltzmann_factor)
    probability = Boltzmann_factor / partition_function

    for bar, p in zip(bars, probability):
        bar.set_width(p)
        bar.set_color(colors[frame])
    
    title.set_text(rf"Boltzmann Distribution ($\beta={beta:.2f}$)")
    return bars

# -----------------------------
# アニメーション生成
# -----------------------------

ani = FuncAnimation(
    fig,
    update,
    frames=len(betas),
    interval=80,
    blit=False
)

savefile = './mp4/absotute_temperature.mp4'
ani.save(savefile, writer='ffmpeg', fps=30, extra_args=['-r', '30'])

plt.show()