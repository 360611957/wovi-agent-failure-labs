"""MIT Sample — Track 04 (Data Structures, Graphs & CPU Cache): CPU L1 Cache Address Bit Slicing.

Practice Hash Table Tombstones, Dijkstra Relaxation, CPU Cache Bit Slicing, and Int32 Overflow Guards
interactively in your browser (zero login): https://wovi.world/course-dsa-arch?utm_source=github&utm_medium=readme#ch3
"""


def decode_cache_address(addr: int, offset_bits: int = 6, index_bits: int = 4) -> dict[str, int]:
    """Slice a memory byte address into L1 cache (tag, set_index, block_offset) fields.

    Default geometry: 64-byte cache lines (offset_bits=6) across 16 sets (index_bits=4).
    """
    offset_mask = (1 << offset_bits) - 1
    index_mask = (1 << index_bits) - 1
    block_offset = addr & offset_mask
    set_index = (addr >> offset_bits) & index_mask
    tag = addr >> (offset_bits + index_bits)
    return {"tag": tag, "set_index": set_index, "block_offset": block_offset}


if __name__ == "__main__":
    for sample_addr in (0x0000, 0x05A3, 0x15A3):
        print(f"addr=0x{sample_addr:04X} -> {decode_cache_address(sample_addr)}")
