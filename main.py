"""Kitchen Perfumery Black Opium: write the frozen inspired-by recipe entry.

The entry text below is the tournament winner, kept byte-identical;
this module only handles writing it to the required output path.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "Black Opium-inspired coffee-vanilla accord first, one 24.0g bottle at 15% oils for Tomas, a night nurse whose scent-sensitive wife sleeps days, so a harsh batch gets binned, not resprayed. Pre-blend coffee CO2 extract 0.8g with vanilla absolute 0.7g until smooth. Heart: jasmine absolute 0.4g, orange blossom absolute 0.4g. Top: pear accord 0.5g, pink pepper oil 0.2g. Base: patchouli oil 0.3g, cedarwood oil 0.3g. Carrier: perfumer's alcohol 20.4g. Stir heart, top and base into the accord, add alcohol last, rest 1 hour, funnel to bottle. Macerate 7 days dark at room temperature, shaking daily; doubling pink pepper turns the pear opening peppery and Tomas loses the whole bottle. Check supplier IFRA sheets, cut any oil over its limit. Patch-test inside the elbow 24 hours; redness means stop."

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
