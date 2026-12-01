with open("./resources/day_1.data") as f:
    # naive solution
    top_n = 3
    # If true, get top N, if false get bottom N
    top = False
    ids = [int(id) for id in f.readlines()]
    # Value is a pointer to avoid needing to re-insert incremented values into the dict
    id_hist: dict[int, list[int]] = {}
    for id in ids:
        cur_count = id_hist.setdefault(id, [0])
        cur_count[0] += 1
    sorted_counts = sorted(id_hist.items(), key=lambda item: item[1])

    if top:
        filtered_counts = sorted_counts[-1 * top_n:]
    else:
        filtered_counts = sorted_counts[:top_n]
    print(filtered_counts)

    mult_val = 1
    for count_item in filtered_counts:
        mult_val *= count_item[0]
    print(mult_val)
