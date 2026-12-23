import os

ENTRY = """Leather-Amber Santal (inspired by Santal 33) - 100 g, 20% parfum
Concentrate 20.00 g + perfumer's alcohol 80.00 g.
TOP 2.40 g: cardamom EO 0.80, violet leaf absolute 10% 0.60,
bergamot FCF 1.00.
HEART 5.60 g: orris butter (15% irones) 1.20,
alpha-isomethyl ionone 1.60, cypriol EO (papyrus) 0.80,
Iso E Super 2.00.
BASE 12.00 g: Javanol 2.40, Polysantol 2.00,
sandalwood EO (S. album) 1.60, Virginia cedarwood 1.20,
Ambroxan 1.40, labdanum absolute 1.20, benzoin resinoid 0.80,
ambrette seed absolute 0.40, leather accord* 0.60,
birch tar rectified 10% 0.40.
*Leather accord: isobutyl quinoline 10% 0.30 +
castoreum replacer 0.30.
Method: weigh base, heart, top into amber glass; stir clear,
add alcohol, shake 1 min. Macerate dark/cool 14 days, shake
daily week one; chill 24 h, coffee-filter, rest 7 days.
Safety: patch-test diluted spray on inner elbow, wait 24 h;
stop if red/itchy. Keep birch tar/isobutyl quinoline at
these traces; avoid broken skin/eyes. Flammable.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
