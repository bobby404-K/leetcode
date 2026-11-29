class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)

        for f, p in items:
            freq[f] += 1

        gain = [0] * (n + 1)

        for f in range(1, n + 1):
            total = 0
            for j in range(f, n + 1, f):
                total += freq[j]
            gain[f] = total - 1

        min_price = min(p for f, p in items)

        offers = sorted(
            (p, gain[f])
            for f, p in items
            if gain[f] > 0 and p <= 2 * min_price
        )

        ans = 0

        for price, count in offers:
            take = min(count, budget // price)
            ans += 2 * take
            budget -= take * price

        return ans + budget // min_price
