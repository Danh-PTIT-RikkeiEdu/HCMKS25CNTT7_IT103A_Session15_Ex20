"""Nghiên cứu so sánh xếp lại nút trực tiếp và chép ra list dùng sorted."""
import random
import sys
import timeit
from chuoi_don import OrderChain


def build_chain(pairs):
    chain = OrderChain()
    for i in range(len(pairs)):
        chain.add(pairs[i][0], pairs[i][1])
    return chain


def sort_via_list(chain):
    if chain.head is None or chain.head.next is None:
        return
    nodes = []
    cur = chain.head
    while cur is not None:
        nodes.append(cur)
        cur = cur.next

    def get_minutes(node):
        return node.minutes

    nodes.sort(key=get_minutes)
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    nodes[-1].next = None
    chain.head = nodes[0]
    chain.tail = nodes[-1]


def main():
    near_pairs = [(f"LZ{k:04d}", k) for k in range(3000)] + [("LZ9999", 1500)]
    rng = random.Random(20)
    rand_pairs = [(f"LZ{k:04d}", rng.randint(0, 5000)) for k in range(3000)]

    for label, pairs in [("3.000 nút gần xếp", near_pairs), ("3.000 nút xáo trộn", rand_pairs)]:
        c1 = build_chain(pairs)
        c2 = build_chain(pairs)

        def run_link():
            c1.sort_by_time()

        def run_list():
            sort_via_list(c2)

        t_link = timeit.timeit(run_link, number=1)
        t_list = timeit.timeit(run_list, number=1)
        print(label, "| Nối nút trực tiếp (giây):", round(t_link, 5), "| Chép ra list (giây):", round(t_list, 5))

    print("Bộ nhớ phụ list 3.001 con trỏ:", sys.getsizeof([None] * 3001), "byte (so với nối nút là O(1))")


if __name__ == "__main__":
    main()
