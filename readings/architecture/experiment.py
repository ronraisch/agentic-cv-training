"""Run with Python 3.10+ in an offline shell. Each assertion tests a prediction."""


def average(grid, width):
    return [
        [
            sum(sum(row[x : x + width]) for row in grid[y : y + width]) / width**2
            for x in range(len(grid[0]) - width + 1)
        ]
        for y in range(len(grid) - width + 1)
    ]


def influence(y, x):
    patch = [[0] * 5 for _ in range(5)]
    patch[y][x] = 1
    direct = average(patch, 5)[0][0]
    stacked = average(average(patch, 3), 3)[0][0]
    return direct, stacked


def costs(channels, expansion):
    c, m, e = channels, channels // 4, expansion * channels
    return {
        "dense": 9 * c * c,
        "bottleneck": c * m + 9 * m * m + m * c,
        "separable": 9 * c + c * c,
        "inverted": c * e + 9 * e + e * c,
    }


def main():
    for y in range(5):
        row = []
        for x in range(5):
            direct, stacked = influence(y, x)
            assert direct == 1 / 25
            paths = (3 - abs(2 - y)) * (3 - abs(2 - x))
            assert abs(stacked - paths / 81) < 1e-12
            row.append(paths)
        print(*row)
    for slope in (-0.2, -1, 0):

        def block(x, weight=slope):
            return x + weight * x

        print("slope", slope, "change", round(block(11) - block(10), 3))
    print(costs(64, 6))
    assert list(costs(64, 6).values()) == [36864, 4352, 4672, 52608]
    for proposals in (2, 13, 14, 20, 200):
        print("regions, crop cost, shared cost", proposals, 4 * proposals, 40 + proposals)
    levels = [64, 32, 16]
    print("boxes", 3 * sum(side**2 for side in levels))
    for weights in ((1, 3), (3, 1)):
        a, b = weights
        print("fusion", weights, (a * 2 + b * 10) / (a + b + 0.0001))


if __name__ == "__main__":
    main()
