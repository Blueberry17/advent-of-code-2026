import networkx as nx

data = open("input.txt").read().split()

network = nx.Graph()
for line in data:
    start, dest = line.split("-")
    for node in dest.split(","):
        network.add_edge(start, node)

# could have used nx.center()!
valid = network.nodes()
while len(valid) > 1:
    to_add = []
    for node in network.nodes():
        if network.degree(node) == 4:
            add = True
            for check in network.neighbors(node):
                if check not in valid:
                    add = False
            if add:
                to_add.append(node)
    valid = to_add
print(valid[0])
