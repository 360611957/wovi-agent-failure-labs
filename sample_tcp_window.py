"""MIT Sample — Track 03 (OS & Computer Networks): TCP Sliding-Window Usable Send Budget.

Practice Virtual Memory LRU, TCP Sliding Windows, Priority Aging, and Atomic CAS interactively
in your browser (zero login): https://wovi.world/course-cs-systems?utm_source=github&utm_medium=readme#ch2
"""


def usable_send_window(cwnd: int, rwnd: int, in_flight: int) -> int:
    """Compute how many new bytes a TCP sender may transmit immediately.

    Effective window is min(cwnd, rwnd). When packet loss halves cwnd below bytes already
    unacknowledged on the wire (in_flight), the usable send budget must clamp safely at 0
    rather than returning a negative byte count.
    """
    effective_ceiling = min(cwnd, rwnd)
    return max(0, effective_ceiling - in_flight)


if __name__ == "__main__":
    for cwnd, rwnd, flight in ((48, 24, 14), (8, 24, 14), (48, 0, 0)):
        print(f"cwnd={cwnd:2d}KB rwnd={rwnd:2d}KB in_flight={flight:2d}KB -> usable={usable_send_window(cwnd, rwnd, flight)}KB")
