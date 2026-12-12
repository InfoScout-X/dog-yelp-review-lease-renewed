"""Your Dog's One-Line Yelp Review of Living With You.

One line, at most 199 characters, in a dog's voice reviewing its
owner like a restaurant: the star rating, the complaints (late
walks, the vacuum, baths), and the one thing it keeps coming back
for, which is why the lease got renewed.
Gate: /output/entry.txt, UTF-8, 1-199 characters, not only whitespace.
Revised: three stars is honest; the paw detail earns the renewal.
"""

import os

TEXT = "★★★☆☆ Walks run late, the vacuum is a war criminal, and 'bath' is betrayal — but he sleeps with one hand on my paw during thunder, so I renewed the lease."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
