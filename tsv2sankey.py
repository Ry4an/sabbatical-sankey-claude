import argparse
import sys
import requests
import plotly.graph_objects as go

parser = argparse.ArgumentParser(
    description="Convert a TSV of financial flows to a Sankey diagram."
)
parser.add_argument("url", nargs="?", help="URL of the TSV file to fetch (reads stdin if omitted)")
parser.add_argument(
    "--percent",
    action="store_true",
    help="Use percent column (col 5) instead of dollar column (col 2)",
)
output_group = parser.add_mutually_exclusive_group()
output_group.add_argument(
    "--save",
    action="store_true",
    help="Save diagram to sabbatical.png instead of displaying it",
)
output_group.add_argument(
    "--show",
    action="store_true",
    help="Display diagram in browser (default)",
)
args = parser.parse_args()

if args.url:
    response = requests.get(args.url)
    response.raise_for_status()
    lines = response.text.splitlines()
else:
    lines = sys.stdin

flows = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    (source, dollars, dest, _, percent) = line.split("\t")
    amount = float(percent.rstrip("%")) if args.percent else float(dollars.lstrip("$").replace(",", ""))
    flows.append((source, dest, amount))

node_names = list(dict.fromkeys(n for flow in flows for n in (flow[0], flow[1])))
node_index = {name: i for i, name in enumerate(node_names)}

sources = [node_index[f[0]] for f in flows]
targets = [node_index[f[1]] for f in flows]
values = [f[2] for f in flows]

if args.percent:
    labels = [f"{v:.1f}%" for v in values]
else:
    labels = [f"${v:,.0f}" for v in values]

fig = go.Figure(go.Sankey(
    node=dict(label=node_names, pad=15, thickness=20),
    link=dict(source=sources, target=targets, value=values, label=labels),
))

fig.update_layout(title_text="Financial Flows", font_size=12)
if args.save:
    fig.write_image("sabbatical.png")
else:
    fig.show()
