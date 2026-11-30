# https://leetcode.com/problems/apply-discount-every-n-orders/?envType=daily-question&envId=2026-11-30
# Apply Discount Every n Orders

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        
        self.count += 1

        bill = sum(
            self.prices[p] * a
            for p, a in zip(product, amount)
        )

        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100

        return float(bill)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)