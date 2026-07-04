import os
import sys
import math
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

NAMA  = "Puji Astuti S."
NIM   = "24533867"
KELAS = "4D TI"
IDENTITAS_SINGKAT = f"{NAMA} | {NIM} | {KELAS}"
IDENTITAS_FULL    = f"Disusun oleh: {NAMA} | NIM: {NIM} | Kelas: {KELAS}"

V = 7
INF = float('inf')
NODE_NAMES = ["A", "B", "C", "D", "E", "F", "G"]
NODE_POS = {
    "A": (0, 0), "B": (2, 2), "C": (5, 2), "D": (2, -2),
    "E": (-3, 0), "F": (7, 0), "G": (3, -4)
}

GRAPH = [
    [0, 4, INF, 2, 3, INF, INF],
    [4, 0, 5, 3, INF, INF, INF],
    [INF, 5, 0, INF, INF, 8, INF],
    [2, 3, INF, 0, INF, INF, INF],
    [3, INF, INF, INF, 0, INF, 7],
    [INF, INF, 8, INF, INF, 0, 6],
    [INF, INF, INF, INF, 7, 6, 0]
]

PALETTE = {
    "primary":   "#2A6F97",
    "secondary": "#61A0AF",
    "accent":    "#F2A541",
    "success":   "#2E8B57",
    "muted":     "#A9B4C0",
    "dark":      "#1B2A3A",
    "grid":      "#DDE3EA",
}

def setup_plot_style():
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": PALETTE["dark"],
        "axes.labelcolor": PALETTE["dark"],
        "axes.titleweight": "bold",
        "text.color": PALETTE["dark"],
        "xtick.color": PALETTE["dark"],
        "ytick.color": PALETTE["dark"],
        "font.size": 10,
        "axes.grid": False,
    })

def print_sep(char='-', length=50):
    print(char * length)

def print_identity_block():
    print_sep('.', 50)
    print(f"  {IDENTITAS_SINGKAT}")
    print_sep('.', 50)

def print_header():
    print("\n" + "="*50)
    print("   AESPA SYNK:PARALLEL LINE - SERVER OPTIMIZATION")
    print(f"        {IDENTITAS_SINGKAT}         ")
    print("="*50)

def coin_change_greedy():
    print("\n  [1] PENUKARAN NAEVIS TOKEN (COIN CHANGE - GREEDY)")
    print_sep()

    try:
        n = int(input("Masukkan banyaknya jenis token : "))
        coins = []
        for i in range(n):
            coins.append(int(input(f"  Token ke-{i+1:2} : ")))
        amount = int(input("Masukkan jumlah token kembalian: "))
    except ValueError:
        print("  [!] Input harus berupa angka valid.")
        return

    ori_amount = amount
    coins.sort(reverse=True)
    res = {coin: 0 for coin in coins}
    total_coins = 0

    for coin in coins:
        if amount >= coin:
            res[coin] = amount // coin
            amount %= coin
            total_coins += res[coin]

    print(f"\n>> HASIL PENUKARAN UNTUK {ori_amount} TOKEN:")
    print_sep()

    has_result = False
    used_coins = []
    used_counts = []

    for coin in coins:
        if res[coin] > 0:
            print(f"  Token {coin:3} : {res[coin]:3} keping")
            used_coins.append(str(coin))
            used_counts.append(res[coin])
            has_result = True

    if not has_result or amount > 0:
        print(f"  [!] Sisa yang tidak bisa ditukar: {amount}")
    else:
        print(f"  [OK] Penukaran berhasil! Total koin: {total_coins}")

    print_identity_block()

    if has_result and used_coins:
        setup_plot_style()
        fig, ax = plt.subplots(figsize=(6, 4))
        bars = ax.bar(used_coins, used_counts, color=PALETTE["primary"],
                       edgecolor=PALETTE["dark"], width=0.5, zorder=3)
        
        for b, v in zip(bars, used_counts):
            ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.05, str(v),
                    ha='center', va='bottom', fontsize=9, fontweight='bold')

        ax.set_xlabel("Denominasi Token")
        ax.set_ylabel("Jumlah Keping")
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax.grid(axis='y', linestyle='--', color=PALETTE["grid"], zorder=0)
        for spine in ["top", "right"]:
            ax.spines[spine].set_visible(False)

        plt.tight_layout()
        plt.show()

def minimize_time_greedy():
    print("\n  [2] ANTRIAN REQUEST DATA SERVER (SJF - GREEDY)")
    print_sep()

    try:
        n = int(input("Masukkan jumlah request data : "))
        jobs = []
        for i in range(n):
            d = int(input(f"  Durasi Request-{i+1:2} (ms): "))
            jobs.append({'duration': d, 'id': i + 1})
    except ValueError:
        print("  [!] Input harus berupa angka.")
        return

    jobs.sort(key=lambda x: x['duration'])
    avg_wait = 0.0
    current_time = 0

    print("\n>> URUTAN PEMROSESAN OPTIMAL (SHORTEST JOB FIRST):")
    print_sep()
    print("  Req-ID | Proc.Time | Waiting Time")
    print_sep('.', 50)

    req_labels = []
    durations = []
    start_times = []

    for job in jobs:
        print(f"    {job['id']:4}   |    {job['duration']:5} ms   |    {float(current_time):5.1f} ms")
        req_labels.append(f"Req-{job['id']}")
        durations.append(job['duration'])
        start_times.append(current_time)

        avg_wait += current_time
        current_time += job['duration']

    print_sep()
    print(f"  Average Waiting Time : {avg_wait / n:.2f} ms")

    print_identity_block()

    setup_plot_style()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(req_labels, durations, left=start_times, color=PALETTE["secondary"],
            edgecolor=PALETTE["dark"], zorder=3)
    
    for i, (s, d) in enumerate(zip(start_times, durations)):
        ax.text(s + d/2, i, f"{d} ms", ha='center', va='center', fontsize=8, color="white", fontweight='bold')

    ax.set_xlabel("Timeline Eksekusi (ms)")
    ax.invert_yaxis()
    ax.grid(axis='x', linestyle='--', color=PALETTE["grid"], zorder=0)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    plt.tight_layout()
    plt.show()

def knapsack_greedy():
    print("\n  [3] ALOKASI BANDWIDTH STREAM (KNAPSACK FRACTIONAL)")
    print_sep()

    capacity = 15
    wt = [2, 4, 5, 3, 3, 8, 6, 7]
    pr = [21, 35, 70, 42, 80, 20, 10, 5]
    layers = ["Cam Angle 1", "Cam Angle 2", "4K Main Stage", "1080p Side", "VR Angle View", "Audio High Res", "Chat Data", "Log Data"]

    items = []
    for i in range(8):
        items.append({
            'id': i + 1, 'name': layers[i], 'weight': wt[i], 'profit': pr[i], 'ratio': pr[i] / wt[i]
        })

    items.sort(key=lambda x: x['ratio'], reverse=True)
    current_weight = 0
    total_profit = 0.0

    print(f"\n>> PROSES ALOKASI BANDWIDTH (Kapasitas: {capacity} Mbps):")
    print_sep()
    print("  ID | Wt | Prf | Rasio  | Status")
    print_sep('.', 50)
    
    allocated_names = []
    allocated_shares = []
    allocated_full = []

    for item in items:
        if current_weight >= capacity:
            break

        print(f"   {item['id']} | {item['weight']:2} | {item['profit']:3} | {item['ratio']:6.2f} | ", end="")

        if current_weight + item['weight'] <= capacity:
            current_weight += item['weight']
            total_profit += item['profit']
            print(f"Diambil PENUH (Sisa: {capacity - current_weight} Mbps)")
            allocated_names.append(item['name'])
            allocated_shares.append(item['weight'])
            allocated_full.append(True)
        else:
            remaining = capacity - current_weight
            fraction_profit = item['profit'] * (remaining / item['weight'])
            total_profit += fraction_profit
            print(f"Diambil PECAHAN ({remaining}/{item['weight']}) = +{fraction_profit:.2f}")
            allocated_names.append(f"{item['name']} (Sebagian)")
            allocated_shares.append(remaining)
            allocated_full.append(False)
            current_weight = capacity

    print_sep()
    print(f"  TOTAL USER SATISFACTION MAKSIMAL : {total_profit:.2f}")

    print_identity_block()

    setup_plot_style()
    fig, ax = plt.subplots(figsize=(8, 3.2))
    left = 0
    colors_cycle = [PALETTE["primary"], PALETTE["secondary"], PALETTE["accent"], PALETTE["success"]]
    
    for i, (name, share, full) in enumerate(zip(allocated_names, allocated_shares, allocated_full)):
        color = colors_cycle[i % len(colors_cycle)]
        ax.barh(0, share, left=left, color=color, edgecolor=PALETTE["dark"],
                hatch='' if full else '//', zorder=3)
        ax.text(left + share/2, 0, name, ha='center', va='center', fontsize=7.5,
                rotation=0, color="white" if full else PALETTE["dark"], fontweight='bold')
        left += share

    ax.set_xlim(0, capacity)
    ax.set_yticks([])
    ax.set_xlabel("Kapasitas Terisi (Mbps)")
    ax.axvline(capacity, color=PALETTE["dark"], linestyle=":", linewidth=1)
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)

    plt.tight_layout()
    plt.show()

def dijkstra(src, prev_list):
    dist = [INF] * V
    visited = [False] * V
    prev_list.clear()
    for _ in range(V):
        prev_list.append([])

    dist[src] = 0
    for _ in range(V - 1):
        u = -1
        for i in range(V):
            if not visited[i] and (u == -1 or dist[i] < dist[u]):
                u = i
        if dist[u] == INF:
            break
        visited[u] = True
        for v in range(V):
            if not visited[v] and GRAPH[u][v] != INF and dist[u] + GRAPH[u][v] < dist[v]:
                dist[v] = dist[u] + GRAPH[u][v]
                prev_list[v] = [u]
    return dist

def get_path(prev_list, src, dest, path):
    if dest == src:
        path.append(NODE_NAMES[src])
        return
    if not prev_list[dest]:
        path.append("N/A")
        return
    get_path(prev_list, src, prev_list[dest][0], path)
    path.append(NODE_NAMES[dest])

def tsp_dijkstra():
    print("\n  [4] RUTE TRANSMISI CDN (TSP - DIJKSTRA)")
    print_sep()
    print("\n>> MATRIKS ADJACENCY GRAF CDN:\n      ", end="")
    for name in NODE_NAMES:
        print(f"{name:4} ", end="")
    print()
    print_sep('-', 40)

    for i in range(V):
        print(f"  {NODE_NAMES[i]} | ", end="")
        for j in range(V):
            val = "INF" if GRAPH[i][j] == INF else str(GRAPH[i][j])
            print(f"{val:4} ", end="")
        print()
    try:
        src = int(input("\nMasukkan node sumber (0=A .. 6=G) : "))
        if src < 0 or src >= V: raise ValueError
    except ValueError:
        print("  [!] Node sumber tidak valid.")
        return

    prev_list = []
    dist = dijkstra(src, prev_list)
    print(f"\n>> HASIL DIJKSTRA DARI NODE {NODE_NAMES[src]}:")
    print_sep()
    print("  Tujuan | Jarak | Rute")
    print_sep('.', 50)

    for i in range(V):
        if i == src:
            continue
        print(f"     {NODE_NAMES[i]}     | ", end="")
        if dist[i] == INF:
            print(" INF  | Tidak terhubung")
        else:
            path_nodes = []
            get_path(prev_list, src, i, path_nodes)
            print(f"{dist[i]:4}  | {' -> '.join(path_nodes)}")
            
    all_dist = []
    for i in range(V):
        dummy = []
        all_dist.append(dijkstra(i, dummy))

    visited_tsp = [False] * V
    tour = []
    current_node = src
    cost_tsp = 0

    visited_tsp[current_node] = True
    tour.append(current_node)

    for _ in range(1, V):
        next_node = -1
        min_d = INF
        for i in range(V):
            if not visited_tsp[i] and all_dist[current_node][i] < min_d:
                min_d = all_dist[current_node][i]
                next_node = i
        if next_node == -1:
            break
        cost_tsp += min_d
        visited_tsp[next_node] = True
        tour.append(next_node)
        current_node = next_node

    cost_tsp += all_dist[current_node][src]
    tour.append(src)

    tour_names = [NODE_NAMES[idx] for idx in tour]
    print(f"\n>> TUR TSP NEAREST NEIGHBOR (BERBASIS DIJKSTRA):")
    print_sep()
    print(f"  Rute Tur : {' -> '.join(tour_names)}")
    print_sep()
    print(f"  TOTAL COST TUR : {cost_tsp} unit latensi")

    print_identity_block()

    setup_plot_style()
    G = nx.Graph()
    for i in range(V):
        for j in range(V):
            if GRAPH[i][j] != INF and GRAPH[i][j] > 0:
                G.add_edge(NODE_NAMES[i], NODE_NAMES[j], weight=GRAPH[i][j])

    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    nx.draw_networkx_nodes(G, NODE_POS, node_color=PALETTE["secondary"], node_size=650,
                            edgecolors=PALETTE["dark"], linewidths=1.2, ax=ax)
    nx.draw_networkx_labels(G, NODE_POS, font_weight='bold', font_color="white", ax=ax)
    nx.draw_networkx_edges(G, NODE_POS, width=1.2, edge_color=PALETTE["muted"], ax=ax)

    tsp_edges = [(tour_names[i], tour_names[i+1]) for i in range(len(tour_names)-1)]
    nx.draw_networkx_edges(G, NODE_POS, edgelist=tsp_edges, width=3.0, edge_color=PALETTE["accent"], ax=ax)

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, NODE_POS, edge_labels=edge_labels, font_size=8, ax=ax)
    ax.axis('off')

    plt.tight_layout()
    plt.show()

def prim_mst():
    print("\n  [51] TOPOLOGI BACKBONE CDN (PRIM'S MST)")
    print_sep()

    parent = [-1] * V
    key = [INF] * V
    mst_set = [False] * V
    key[0] = 0

    for _ in range(V - 1):
        u = -1
        for v in range(V):
            if not mst_set[v] and (u == -1 or key[v] < key[u]):
                u = v
        mst_set[u] = True
        for v in range(V):
            if GRAPH[u][v] != INF and not mst_set[v] and GRAPH[u][v] < key[v]:
                parent[v] = u
                key[v] = GRAPH[u][v]

    total_cost = 0
    print("  Edge MST        | Bobot")
    print_sep('-', 48)
    prim_edges = []
    for i in range(1, V):
        if parent[i] != -1:
            print(f"  {NODE_NAMES[parent[i]]} - {NODE_NAMES[i]:12} |  {GRAPH[i][parent[i]]}")
            total_cost += GRAPH[i][parent[i]]
            prim_edges.append((NODE_NAMES[parent[i]], NODE_NAMES[i]))
    print_sep()
    print(f"  TOTAL BIAYA MST (PRIM) : {total_cost} unit")
    return prim_edges

def kruskal_mst():
    print("\n  [52] TOPOLOGI BACKBONE CDN (KRUSKAL MST)")
    print_sep()

    edges = []
    for i in range(V):
        for j in range(i + 1, V):
            if GRAPH[i][j] != INF:
                edges.append({'u': i, 'v': j, 'w': GRAPH[i][j]})

    edges.sort(key=lambda x: x['w'])
    parent_arr = list(range(V))
    rank_arr = [0] * V

    def find_parent(x):
        if parent_arr[x] == x:
            return x
        parent_arr[x] = find_parent(parent_arr[x])
        return parent_arr[x]
    def unite_nodes(x, y):
        px = find_parent(x)
        py = find_parent(y)
        if rank_arr[px] < rank_arr[py]:
            px, py = py, px
        parent_arr[py] = px
        if rank_arr[px] == rank_arr[py]:
            rank_arr[px] += 1

    total_cost = 0
    print("  Edge MST        | Bobot | Status")
    print_sep('-', 48)

    for e in edges:
        ok = find_parent(e['u']) != find_parent(e['v'])
        if ok:
            unite_nodes(e['u'], e['v'])
            total_cost += e['w']
        status = "DIPILIH" if ok else "Diabaikan (Siklus)"
        print(f"  {NODE_NAMES[e['u']]} - {NODE_NAMES[e['v']]:12} |   {e['w']}    | {status}")

    print_sep()
    print(f"  TOTAL BIAYA MST (KRUSKAL) : {total_cost} unit")

def run_mst_combined():
    prim_edges = prim_mst()
    kruskal_mst()

    print_identity_block()

    setup_plot_style()
    G = nx.Graph()
    for i in range(V):
        for j in range(V):
            if GRAPH[i][j] != INF and GRAPH[i][j] > 0:
                G.add_edge(NODE_NAMES[i], NODE_NAMES[j], weight=GRAPH[i][j])

    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    nx.draw_networkx_nodes(G, NODE_POS, node_color=PALETTE["success"], node_size=650,
                            edgecolors=PALETTE["dark"], linewidths=1.2, ax=ax)
    nx.draw_networkx_labels(G, NODE_POS, font_weight='bold', font_color="white", ax=ax)
    nx.draw_networkx_edges(G, NODE_POS, width=1.0, edge_color=PALETTE["muted"], style='dashed', ax=ax)
    nx.draw_networkx_edges(G, NODE_POS, edgelist=prim_edges, width=3.0, edge_color=PALETTE["primary"], ax=ax)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, NODE_POS, edge_labels=edge_labels, font_size=8, ax=ax)

    ax.axis('off')
    plt.tight_layout()
    plt.show()

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def run_merge_sort():
    print("\n  [6] MERGE SORT (LOG ERROR SERVER - DIVIDE & CONQUER)")
    print_sep()

    try:
        n = int(input("Jumlah data log : "))
        print("Masukkan ID Log secara berurutan (pisahkan dengan spasi): ")
        raw_input = input().split()
        arr = [int(x) for x in raw_input[:n]]
    except (ValueError, IndexError):
        print("  [!] Input urutan log tidak valid.")
        return

    orig_arr = list(arr)
    sorted_arr = merge_sort(arr)

    print(f"\n>> DATA SEBELUM DIURUTKAN : {' '.join(map(str, orig_arr))}")
    print(f">> LOG TERURUT (MERGE SORT) : {' '.join(map(str, sorted_arr))}")

    print_identity_block()

    setup_plot_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    indices = list(range(len(orig_arr)))

    ax1.bar(indices, orig_arr, color=PALETTE["muted"], edgecolor=PALETTE["dark"], zorder=3)
    ax1.set_title("Sebelum Sorting")
    ax1.set_ylabel("ID Kode Log")
    ax1.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax1.grid(axis='y', linestyle='--', color=PALETTE["grid"], zorder=0)

    ax2.bar(indices, sorted_arr, color=PALETTE["primary"], edgecolor=PALETTE["dark"], zorder=3)
    ax2.set_title("Setelah Merge Sort")
    ax2.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax2.grid(axis='y', linestyle='--', color=PALETTE["grid"], zorder=0)

    plt.tight_layout()
    plt.show()

def quick_sort_descending(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x >= pivot]
    right = [x for x in arr[:-1] if x < pivot]
    return quick_sort_descending(left) + [pivot] + quick_sort_descending(right)

def run_quick_sort():
    print("\n  [7] QUICK SORT (RANKING TOP FANS MY - DIVIDE & CONQUER)")
    print_sep()

    try:
        n = int(input("Jumlah user : "))
        print("Masukkan Skor Interaksi (pisahkan dengan spasi): ")
        raw_input = input().split()
        arr = [int(x) for x in raw_input[:n]]
    except (ValueError, IndexError):
        print("  [!] Input skor salah.")
        return

    sorted_arr = quick_sort_descending(arr)

    print(f"\n>> SKOR SEBELUM DIURUTKAN : {' '.join(map(str, arr))}")
    print(f">> SKOR TERURUT DESCENDING : {' '.join(map(str, sorted_arr))}\n")
    print("  --- RANKING TOP FANS ---")
    print_sep('.', 48)

    fan_labels = []
    for i in range(len(sorted_arr)):
        print(f"  Rank #{i+1:2} : Skor {sorted_arr[i]}")
        fan_labels.append(f"Rank {i+1}")

    print_identity_block()

    setup_plot_style()
    fig, ax = plt.subplots(figsize=(6, 4))
    bar_colors = [PALETTE["accent"] if i == 0 else PALETTE["primary"] for i in range(len(sorted_arr))]
    bars = ax.bar(fan_labels, sorted_arr, color=bar_colors, edgecolor=PALETTE["dark"], width=0.6, zorder=3)
    
    for b, v in zip(bars, sorted_arr):
        ax.text(b.get_x() + b.get_width()/2, b.get_height(), str(v), ha='center', va='bottom',
                fontsize=8, fontweight='bold')

    ax.set_ylabel("Skor Poin Interaksi")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis='y', linestyle=':', color=PALETTE["grid"], zorder=0)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    plt.tight_layout()
    plt.show()

def main():
    while True:
        print_header()
        print("Be MY æ! This is the Main Menu:")
        print_sep()
        print("  1. Penukaran NAEVIS Token")
        print("  2. Antrian Request Data")
        print("  3. Alokasi Bandwidth Stream")
        print("  4. Rute Transmisi Data CDN")
        print("  5. Topologi Jaringan Backbone")
        print("  6. Sorting Log Error Server")
        print("  7. Ranking Top Fans MY")
        print("  0. Keluar Program")
        print_sep()

        choice = input("  Masukkan pilihan [0-7] : ").strip()
        if choice == '1':
            coin_change_greedy()
        elif choice == '2':
            minimize_time_greedy()
        elif choice == '3':
            knapsack_greedy()
        elif choice == '4':
            tsp_dijkstra()
        elif choice == '5':
            run_mst_combined()
        elif choice == '6':
            run_merge_sort()
        elif choice == '7':
            run_quick_sort()
        elif choice == '0':
            print("\n  [SYSTEM] Shutdown Server ... Be MY æ!, Goodbye!")
            sys.exit(0)
        else:
            print("\n  [ERROR] Ga valdi nih! Coba lagii yaw ^^")

        input("\n  Tekan ENTER untuk kembali ke menu...")

if __name__ == "__main__":
    main()