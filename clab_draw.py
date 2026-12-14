#!/usr/bin/env python3
"""
วาด network diagram จากไฟล์ topology ของ Containerlab (.clab.yml)

ติดตั้ง:  pip install pyyaml networkx matplotlib
ใช้งาน:   python clab_draw.py lab1.clab.yml
          python clab_draw.py lab1.clab.yml -o diagram.png
"""
import argparse
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import yaml

# สีของแต่ละประเภทอุปกรณ์ (เดาจากชื่อ node / image / kind)
ROLE_STYLE = {
    "router": {"color": "#2563eb", "label": "Router"},
    "switch": {"color": "#16a34a", "label": "Switch"},
    "host":   {"color": "#f59e0b", "label": "Host / PC"},
    "other":  {"color": "#6b7280", "label": "Other"},
}


def guess_role(name: str, node: dict) -> str:
    text = f"{name} {node.get('kind', '')} {node.get('image', '')}".lower()
    if any(k in text for k in ("frr", "srlinux", "ceos", "xrd", "vyos", "vmx", "csr", "router")) \
            or name.lower().startswith(("r", "rtr")):
        if any(k in name.lower() for k in ("leaf", "spine", "sw")):
            return "switch"
        return "router"
    if any(k in text for k in ("leaf", "spine", "switch", "sw")):
        return "switch"
    if any(k in text for k in ("alpine", "ubuntu", "debian", "host", "pc", "client", "server", "srv")):
        return "host"
    return "other"


def load_topology(path: Path):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    topo = data.get("topology", {})
    nodes = topo.get("nodes", {}) or {}
    links = topo.get("links", []) or []
    return data.get("name", path.stem), nodes, links


def build_graph(nodes: dict, links: list) -> nx.MultiGraph:
    g = nx.MultiGraph()
    for name, node in nodes.items():
        node = node or {}
        g.add_node(name, role=guess_role(name, node),
                   kind=node.get("kind", ""), image=node.get("image", ""))
    for link in links:
        eps = link.get("endpoints", [])
        if len(eps) != 2:
            continue  # ข้าม link พิเศษที่ไม่ใช่แบบ node-to-node
        (a, ia), (b, ib) = (e.split(":", 1) for e in eps)
        g.add_edge(a, b, a_if=ia, b_if=ib, a=a, b=b)
    return g


def draw(name: str, g: nx.MultiGraph, out: Path):
    pos = nx.kamada_kawai_layout(g) if g.number_of_edges() else nx.spring_layout(g, seed=1)

    fig, ax = plt.subplots(figsize=(11, 7))
    ax.set_title(f"Containerlab topology: {name}", fontsize=15, pad=16)

    # เส้นเชื่อม (ถ้ามีหลายเส้นระหว่างคู่เดียวกันจะดัดโค้ง)
    pair_count = defaultdict(int)
    for u, v, k, d in g.edges(keys=True, data=True):
        idx = pair_count[frozenset((u, v))]
        pair_count[frozenset((u, v))] += 1
        rad = 0 if idx == 0 else 0.25 * (1 if idx % 2 else -1) * ((idx + 1) // 2)
        nx.draw_networkx_edges(g, pos, edgelist=[(u, v)], ax=ax, width=2,
                               edge_color="#94a3b8", connectionstyle=f"arc3,rad={rad}",
                               arrows=True, arrowstyle="-", node_size=2600)

        # ชื่อ interface ใกล้ปลายเส้นแต่ละด้าน
        for node, iface in ((d["a"], d["a_if"]), (d["b"], d["b_if"])):
            other = d["b"] if node == d["a"] else d["a"]
            (x1, y1), (x2, y2) = pos[node], pos[other]
            t = 0.28
            ax.text(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, iface, fontsize=9,
                    ha="center", va="center", color="#334155",
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#cbd5e1", lw=0.8))

    # node
    for role, style in ROLE_STYLE.items():
        members = [n for n, d in g.nodes(data=True) if d["role"] == role]
        if members:
            nx.draw_networkx_nodes(g, pos, nodelist=members, ax=ax, node_size=2600,
                                   node_color=style["color"], edgecolors="white", linewidths=2,
                                   label=style["label"])
    nx.draw_networkx_labels(g, pos, ax=ax, font_size=11, font_weight="bold", font_color="white")

    # ชื่อ image ใต้แต่ละ node
    for n, d in g.nodes(data=True):
        x, y = pos[n]
        ax.text(x, y - 0.13, d["image"] or d["kind"], fontsize=8, ha="center",
                va="top", color="#475569",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))

    ax.legend(loc="lower left", frameon=False, markerscale=0.4, fontsize=10)
    ax.margins(0.18)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    print(f"saved -> {out}")


def main():
    p = argparse.ArgumentParser(description="Draw a network diagram from a containerlab topology file")
    p.add_argument("topology", type=Path, help="path to .clab.yml")
    p.add_argument("-o", "--output", type=Path, help="output image (.png / .svg / .pdf)")
    args = p.parse_args()

    name, nodes, links = load_topology(args.topology)
    g = build_graph(nodes, links)
    out = args.output or Path(f"{name}_topology.png")
    draw(name, g, out)


if __name__ == "__main__":
    main()
