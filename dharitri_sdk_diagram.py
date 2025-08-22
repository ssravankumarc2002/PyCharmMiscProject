import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.patches as mpatches

# Define modules grouped by layer (User at the very top)
layers = {
    "User": ["User"],
    "Identity": ["wallet", "accounts", "account_management"],
    "Foundation": ["core", "builders", "entrypoints", "abi"],
    "Features": ["transfers", "token_management", "delegation", "smart_contracts", "validators"],
    "Network": ["network_providers", "relayed", "native_auth"],
    "Security": ["ledger"],
    "Utility": ["testutils"],
    "Blockchain": ["Blockchain"]
}

# Define edges with labels (relations)
edges_with_labels = {
    ("User", "wallet"): "uses",
    ("User", "accounts"): "owns",
    ("wallet", "accounts"): "manages",
    ("wallet", "account_management"): "creates/imports",
    ("wallet", "ledger"): "signs via",
    ("wallet", "native_auth"): "authenticates",
    ("accounts", "network_providers"): "queries",
    ("account_management", "network_providers"): "manages",
    ("builders", "transfers"): "builds tx",
    ("builders", "token_management"): "builds tx",
    ("builders", "delegation"): "builds tx",
    ("builders", "smart_contracts"): "builds call",
    ("core", "builders"): "foundation",
    ("core", "abi"): "encodes",
    ("core", "entrypoints"): "defines",
    ("abi", "smart_contracts"): "ABI for",
    ("smart_contracts", "network_providers"): "sends",
    ("transfers", "network_providers"): "sends",
    ("token_management", "network_providers"): "sends",
    ("delegation", "network_providers"): "sends",
    ("validators", "network_providers"): "queries",
    ("relayed", "network_providers"): "relays",
    ("network_providers", "Blockchain"): "to chain",
}

# Create graph
G = nx.DiGraph()
G.add_edges_from(edges_with_labels.keys())

# Assign hierarchical layout positions
layer_pos = {}
y = 0
for layer, nodes in layers.items():
    for i, node in enumerate(nodes):
        layer_pos[node] = (i - len(nodes)/2, -y)  # spread horizontally, step down vertically
    y += 2

# Color mapping
layer_colors = {
    "User": "#1abc9c",
    "Foundation": "#f39c12",
    "Identity": "#3498db",
    "Features": "#2ecc71",
    "Network": "#9b59b6",
    "Security": "#e74c3c",
    "Utility": "#95a5a6",
    "Blockchain": "#34495e",
}
node_colors = [layer_colors[layer] for layer, nodes in layers.items() for node in nodes if node in G.nodes]

# Draw graph
plt.figure(figsize=(15, 14))
nx.draw_networkx(
    G, pos=layer_pos,
    with_labels=True,
    node_color=node_colors,
    node_size=3000,
    font_size=9,
    font_color="white",
    edge_color="gray",
    arrowsize=15,
    width=1.2
)

# Draw edge labels
nx.draw_networkx_edge_labels(
    G, pos=layer_pos,
    edge_labels=edges_with_labels,
    font_size=8,
    font_color="black",
    label_pos=0.5
)

plt.title("End-to-End Flow of dharitri_py_sdk Modules", fontsize=16)
plt.axis("off")

# Add legend
patches = [mpatches.Patch(color=color, label=layer) for layer, color in layer_colors.items()]
plt.legend(handles=patches, loc="lower center", ncol=4, fontsize=10, bbox_to_anchor=(0.5, -0.1))

# Save files
plt.savefig("dharitri_sdk_flow.png", format="png", bbox_inches="tight")
plt.savefig("dharitri_sdk_flow.pdf", format="pdf", bbox_inches="tight")
plt.show()

print("✅ Saved as 'dharitri_sdk_flow.png' and 'dharitri_sdk_flow.pdf'")
