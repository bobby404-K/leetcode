class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0

        # Map product ID to its price
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:

        # Count the customer
        self.count += 1

        # Calculate subtotal
        bill = 0

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        # Apply discount to every nth customer
        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product, amount)
