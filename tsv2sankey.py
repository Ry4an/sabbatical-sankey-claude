import argparse
import sys

parser = argparse.ArgumentParser(
    description="Convert a TSV of financial flows to SankeyMatic input."
)
parser.add_argument(
    "--percent",
    action="store_true",
    help="Use percent column (col 5) instead of dollar column (col 2)",
)
args = parser.parse_args()

for line in sys.stdin:
    line = line.strip()
    (source, dollars, dest, _, percent) = line.split("\t")
    amount = percent.rstrip("%") if args.percent else dollars.lstrip("$")
    print(f"{source} [{amount}] {dest}")


print("""
// === Settings ===

size w 600
 h 600
margin l 12
 r 12
 t 18
 b 20
bg color #ffffff
 transparent N
node w 12
 h 50
 spacing 75
 border 0
 theme a
 color #888888
 opacity 1
flow curvature 0.5
 inheritfrom outside-in
 color #999999
 opacity 0.45
layout order automatic
 justifyorigins N
 justifyends N
 reversegraph N
 attachincompletesto nearest
labels color #000000
 hide N
 highlight 0.75
 fontface sans-serif
 linespacing 0.2
 relativesize 110
 magnify 100
labelname appears Y
 size 16
 weight 400
labelvalue appears Y
 fullprecision Y
 position below
 weight 400
labelposition autoalign 0
 scheme auto
 first before
 breakpoint 4
value format ',.'
""",
" prefix '$'" if not args.percent else " suffix '%'",
"""
themeoffset a 6
 b 0
 c 0
 d 0
meta mentionsankeymatic N
 listimbalances Y
""")
