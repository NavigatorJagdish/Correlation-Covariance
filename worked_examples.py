from math import isclose
from statistics import correlation, covariance, mean


def average_ranks(values):
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        rank = mean((start + 1, end))
        for index in order[start:end]:
            ranks[index] = rank
        start = end
    return ranks


def main():
    x = [2, 4, 6, 8]
    y = [3, 7, 5, 10]
    a = [10, 20, 30, 40, 50]
    b = [8, 14, 18, 24, 28]
    heights = [150, 160, 165, 170, 180]
    weights = [50, 55, 58, 62, 70]
    steps = [1, 2, 3, 4, 5]
    decline = [15, 12, 9, 7, 3]
    portfolio_a = [8, 10, 12, 9, 11]
    portfolio_b = [6, 9, 11, 8, 10]
    ranks = [10, 20, 20, 30, 40]
    print(f"Q6 sample covariance: {covariance(x, y):.4f}")
    print(f"Q7 Pearson correlation: {correlation(a, b):.4f}")
    print(f"Q8 height and weight correlation: {correlation(heights, weights):.4f}")
    print(f"Q9 downward pattern: {correlation(steps, decline):.4f}")
    print(f"Q10 sample covariance: {covariance(portfolio_a, portfolio_b):.4f}")
    print(f"Q10 Pearson correlation: {correlation(portfolio_a, portfolio_b):.4f}")
    spearman = correlation(average_ranks(ranks), average_ranks(steps))
    print(f"Spearman correlation with tied ranks: {spearman:.4f}")
    assert average_ranks(ranks) == [1, 2.5, 2.5, 4, 5]
    assert isclose(covariance(x, y), 19 / 3)
    assert isclose(correlation(heights, weights), correlation([height / 100 for height in heights], weights))
    assert isclose(covariance([height / 100 for height in heights], weights), covariance(heights, weights) / 100)
    assert correlation(steps, decline) < 0
    assert isclose(covariance(portfolio_a, portfolio_b), 3)


if __name__ == "__main__":
    main()
