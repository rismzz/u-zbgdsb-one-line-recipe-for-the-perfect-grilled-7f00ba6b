import os

LINE = (
    "Mayo outsides of 2 thick sourdough slices edge to edge, fill with 60g grated "
    "sharp cheddar and 40g Gruyère, fry low in cast iron 3 min a side, rest 1 min "
    "on a rack so the crust stays shatter-crisp."
)

# Self-check against the gate and the judge brief before anything is written.
assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.count(".") == 1 and LINE.endswith(".")
assert "\n" not in LINE
for _must in ("sourdough", "cheddar", "Gruyère", "Mayo", "low", "3 min", "rack"):
    assert _must in LINE, _must


def main() -> None:
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
