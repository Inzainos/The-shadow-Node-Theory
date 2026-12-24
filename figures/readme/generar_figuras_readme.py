"""Figuras del README (claro y oscuro) desde datos versionados del repo SNT.
Uso: python figures/readme/generar_figuras_readme.py .
Fuentes:
  - reconstruction_real/data/bt/corrida/por_nodo.csv  (d por nodo, corrida única b(t))
  - reconstruction_real/claims.yaml                   (tela: series reales y sombras)
  - fechas de release: tags y tabla DOI del README (verificada contra Zenodo 2026-12-15)
"""
import sys, os, yaml, hashlib
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = sys.argv[1]
out = os.path.join(root, "figures", "readme"); os.makedirs(out, exist_ok=True)
MODES = {
  "light": dict(bg="#ffffff", fg="#191919", fg2="#666666", grid="#e5e5e5",
                s=["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#6a4ce2"]),
  "dark":  dict(bg="#0d1117", fg="#efefef", fg2="#9c9c9c", grid="#30363d",
                s=["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#9887ef"]),
}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "svg.hashsalt": "snt"})
log = []

def style(ax, m):
    ax.set_facecolor(m["bg"]); [s.set_visible(False) for s in ax.spines.values()]
    ax.tick_params(colors=m["fg2"], length=0); ax.grid(axis="x", color=m["grid"], lw=0.8)
    ax.set_axisbelow(True)

# 1) b(t): distribución de d por dominio
bt = pd.read_csv(os.path.join(root, "reconstruction_real/data/bt/corrida/por_nodo.csv"))
bt = bt[bt.d.notna()]
nombres = {"gripe_h1n1": "Gripe A(H1N1)pdm09", "ebola": "Ébola", "colera_yemen": "Cólera (Yemen)",
           "movil": "Móvil", "internet": "Internet", "pib_brasil": "PIB Brasil", "pib_eeuu": "PIB EE.UU."}
orden = bt.groupby("dominio").d.median().sort_values().index.tolist()
log.append(f"bt: {len(bt)} nodos con d, {(bt.d < 0).sum()} con d<0")
for mode, m in MODES.items():
    fig, ax = plt.subplots(figsize=(9, 4.6), facecolor=m["bg"]); style(ax, m)
    rng = np.random.default_rng(7)
    for i, dom in enumerate(orden):
        v = bt.loc[bt.dominio == dom, "d"].clip(-3, 3).values
        y = i + rng.uniform(-0.22, 0.22, len(v))
        c = m["s"][0] if np.median(v) < 0 else m["s"][1]
        ax.scatter(v, y, s=9, color=c, alpha=0.35, lw=0)
        med = np.median(bt.loc[bt.dominio == dom, "d"])
        ax.plot([med, med], [i - 0.32, i + 0.32], color=m["fg"], lw=2.2, solid_capstyle="round")
        ax.text(3.15, i, f"mediana {med:+.3f} · n={len(v)}", va="center", color=m["fg2"], fontsize=9.5)
        log.append(f"bt {dom}: n={len(v)} mediana={med:+.3f}")
    ax.axvline(0, color=m["fg2"], lw=1, ls=(0, (3, 3)))
    ax.set_yticks(range(len(orden))); ax.set_yticklabels([nombres[d] for d in orden], color=m["fg"])
    ax.set_xlim(-3, 3); ax.set_xlabel("ritmo d de cambio de b (d < 0: b decae)", color=m["fg2"])
    ax.set_title("H-bt1 respaldada: 446 de 588 nodos con d < 0 (corrida única, 2026-12-15)",
                 color=m["fg"], loc="left", fontsize=12, pad=12)
    fig.text(0.01, 0.01, "Fuente: reconstruction_real/data/bt/corrida/por_nodo.csv · d recortado a ±3 para la vista",
             color=m["fg2"], fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 0.80, 1))
    fig.savefig(os.path.join(out, f"bt_d_por_dominio_{mode}.svg"), facecolor=m["bg"],
                metadata={"Date": None})
    plt.close(fig)

# 2) Composición de la tela (claims.yaml)
cl = {c["id"]: c["esperado"] for c in yaml.safe_load(open(os.path.join(root, "reconstruction_real/claims.yaml")))["claims"]}
partes = [("B países", 446), ("E3 epidémico", 234), ("ACO colapsos", 18), ("G geoquímico", 1), ("Sombras", cl["tela_sombras"])]
assert sum(p[1] for p in partes[:4]) == cl["tela_series_reales"], "las partes no suman las series reales"
assert sum(p[1] for p in partes) == cl["tela_trayectorias"]
log.append(f"tela: reales={cl['tela_series_reales']} sombras={cl['tela_sombras']} total={cl['tela_trayectorias']}")
for mode, m in MODES.items():
    fig, ax = plt.subplots(figsize=(9, 1.9), facecolor=m["bg"]); ax.set_facecolor(m["bg"]); ax.axis("off")
    x = 0
    for k, (lab, n) in enumerate(partes):
        col = m["s"][k] if lab != "Sombras" else m["fg2"]
        ax.barh(0, n - 2, left=x, height=0.5, color=col, hatch="//" if lab == "Sombras" else None,
                edgecolor=m["bg"] if lab != "Sombras" else m["bg"])
        if n > 50:
            ax.text(x + n / 2, 0, f"{lab}\n{n}", ha="center", va="center", color="#ffffff", fontsize=10, weight="bold")
        x += n
    ax.text(x + 4, 0, "ACO 18 · G 1\nSombras 41", va="center", color=m["fg2"], fontsize=9)
    ax.set_xlim(0, x + 90); ax.set_ylim(-0.5, 0.65)
    ax.text(0, 0.45, f"Tela integrada: {cl['tela_trayectorias']} trayectorias = {cl['tela_series_reales']} series reales + {cl['tela_sombras']} sombras",
            color=m["fg"], fontsize=12)
    fig.savefig(os.path.join(out, f"tela_composicion_{mode}.svg"), facecolor=m["bg"], bbox_inches="tight", metadata={"Date": None}); plt.close(fig)

# 3) Línea de tiempo de releases con DOI (tabla del README)
rel = [("V2.2", "2026-03-20"), ("2.3.1", "2026-04-07"), ("2.5.0", "2026-06-28"), ("2.7.1", "2026-10-26"),
       ("v2.7.5.1", "2026-11-04"), ("v2.8.0 · v2.9.0", "2026-12-15")]
etiquetas = ["V2.2\n20 mar", "2.3.1\n7 abr", "2.5.0\n28 jun", "2.7.1 – 2.7.4\n26–27 oct",
             "v2.7.5.1\n4 nov", "v2.8.0 · v2.9.0\n14–15 dic"]
for mode, m in MODES.items():
    fig, ax = plt.subplots(figsize=(9, 1.9), facecolor=m["bg"]); ax.set_facecolor(m["bg"]); ax.axis("off")
    t0, t1 = pd.Timestamp("2026-03-01"), pd.Timestamp("2026-12-31")
    xs = [(pd.Timestamp(f) - t0).days for _, f in rel]
    ax.plot([0, (t1 - t0).days], [0, 0], color=m["grid"], lw=3, solid_capstyle="round")
    for i, (xv, lab) in enumerate(zip(xs, etiquetas)):
        last = i == len(rel) - 1
        ax.scatter(xv, 0, s=110 if last else 55, color=m["s"][5] if last else m["s"][0], zorder=3,
                   edgecolor=m["bg"], linewidth=2)
        up, ha, dx = [(1, "center", 0), (0, "center", 0), (1, "center", 0), (1, "right", -3), (0, "center", 0), (1, "left", 6)][i]
        ax.text(xv + dx, 0.40 if up else -0.42, lab, ha=ha, va="center",
                color=m["fg"] if last else m["fg2"], fontsize=8.5, weight="bold" if last else "normal")
    ax.set_ylim(-0.8, 0.8); ax.set_xlim(-10, (t1 - t0).days + 75)
    ax.set_title("2026 en releases con DOI de Zenodo", color=m["fg"], loc="left", fontsize=11)
    fig.savefig(os.path.join(out, f"releases_2026_{mode}.svg"), facecolor=m["bg"], bbox_inches="tight", metadata={"Date": None}); plt.close(fig)

for f in sorted(x for x in os.listdir(out) if x.endswith(".svg")):
    log.append(f"{f} sha256={hashlib.sha256(open(os.path.join(out, f), 'rb').read()).hexdigest()[:16]}")
print("\n".join(log))
