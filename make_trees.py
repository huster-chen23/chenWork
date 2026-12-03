import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Times New Roman"

# node = (x, y, label); edges given explicitly as index pairs
def draw(nodes, edges, out):
    fig, ax = plt.subplots(figsize=(2.9, 2.0), dpi=220)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    for a, b in edges:
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
        ax.plot([x1, x2], [y1, y2], color="black", lw=1.1, zorder=1, solid_capstyle="round")
    for x, y, lab in nodes:
        ax.add_patch(plt.Circle((x, y), 0.072, facecolor="white", edgecolor="black", lw=1.1, zorder=2))
        ax.text(x, y, lab, ha="center", va="center", fontsize=12, zorder=3)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)

Y = (0.84, 0.46, 0.08)          # y of level 0, 1, 2
def row3(roots, mids, leaves):
    return [(0.50, Y[0], roots),
            (0.25, Y[1], mids[0]), (0.75, Y[1], mids[1]),
            (0.10, Y[2], leaves[0]), (0.40, Y[2], leaves[1]),
            (0.60, Y[2], leaves[2]), (0.90, Y[2], leaves[3])]
E3 = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]

# input tree  Br(Br(E,1,E), 3, Br(E,2,E))  5  Br(Br(E,9,E), 8, Br(E,7,E))
draw(row3("5", ("3", "8"), ("1", "2", "9", "7")), E3,
     r"F:\download\桌面\函数式\tree_input.png")
# result tree Br(Br(E,5,E), 2, Br(E,3,E))  1  Br(Br(E,8,E), 7, Br(E,9,E))
draw(row3("1", ("2", "7"), ("5", "3", "8", "9")), E3,
     r"F:\download\桌面\函数式\tree_output.png")
print("ok")
