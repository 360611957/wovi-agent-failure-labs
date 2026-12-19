"""MIT Sample — Track 02 (Database Storage Engines): 4KB Page Scan vs. B+ Tree Separator Routing.

Practice all 4 Database Storage Engine chapters (B+ Trees, MVCC, Deadlocks, WAL) interactively
in your browser (zero login): https://wovi.world/course-databases?utm_source=github&utm_medium=readme#ch1
"""


def route_btree_page(separators: list[int], children: list[int], search_key: int) -> int:
    """Select child page pointer using the right-inclusive B+ Tree separator convention.

    Given k sorted separator keys and k + 1 child page IDs:
    - search_key < separators[0] -> children[0]
    - search_key >= separators[i] -> advances to children[i + 1]
    """
    if len(children) != len(separators) + 1:
        raise ValueError("Internal B+ Tree page with k separators must hold k + 1 child pointers.")
    slot = 0
    for sep in separators:
        if search_key >= sep:
            slot += 1
        else:
            break
    return children[slot]


if __name__ == "__main__":
    seps = [20, 50, 80]
    kids = [1001, 1002, 1003, 1004]
    for key in (7, 20, 49, 50, 95):
        print(f"key={key:2d} -> child_page={route_btree_page(seps, kids, key)}")
