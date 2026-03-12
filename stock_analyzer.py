from collections import deque

class StockAnalyzer:
    def __init__(self):
        self.prices = []
    
    def add_price(self, price):
        self.prices.append(price)
    
    def next_greater_price(self):
        n = len(self.prices)
        result = [-1] * n
        stack = []
        
        for i in range(n - 1, -1, -1):
            while stack and stack[-1] <= self.prices[i]:
                stack.pop()
            if stack:
                result[i] = stack[-1]
            stack.append(self.prices[i])
        
        return result
    
    def max_profit(self):
        if not self.prices:
            return 0
        
        min_price = float('inf')
        max_profit = 0
        
        for price in self.prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        
        return max_profit
    
    def moving_average(self, window=3):
        if len(self.prices) < window:
            return []
        
        result = []
        window_sum = sum(self.prices[:window])
        result.append(window_sum / window)
        
        for i in range(window, len(self.prices)):
            window_sum = window_sum - self.prices[i - window] + self.prices[i]
            result.append(window_sum / window)
        
        return result
    
    def stream_moving_average(self, window=3):
        queue = deque(maxlen=window)
        averages = []
        
        for price in self.prices:
            queue.append(price)
            if len(queue) == window:
                averages.append(sum(queue) / window)
        
        return averages
    
    def max_profit_multiple_transactions(self):
        profit = 0
        for i in range(1, len(self.prices)):
            if self.prices[i] > self.prices[i - 1]:
                profit += self.prices[i] - self.prices[i - 1]
        return profit

if __name__ == "__main__":
    print("\n=== STOCK PRICE ANALYZER ===")
    analyzer = StockAnalyzer()
    
    while True:
        print("\n" + "="*40)
        print("1. Add Stock Price")
        print("2. View All Prices")
        print("3. Next Greater Price")
        print("4. Max Profit (Single Transaction)")
        print("5. Max Profit (Multiple Transactions)")
        print("6. Moving Average")
        print("7. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            price = float(input("Enter stock price: "))
            analyzer.add_price(price)
            print(f"✓ Added price: ${price:.2f}")
        elif choice == '2':
            if analyzer.prices:
                print(f"Prices: {analyzer.prices}")
            else:
                print("No prices added yet")
        elif choice == '3':
            result = analyzer.next_greater_price()
            print(f"Next greater prices: {result}")
        elif choice == '4':
            profit = analyzer.max_profit()
            print(f"Max profit (single): ${profit:.2f}")
        elif choice == '5':
            profit = analyzer.max_profit_multiple_transactions()
            print(f"Max profit (multiple): ${profit:.2f}")
        elif choice == '6':
            window = int(input("Enter window size: "))
            avg = analyzer.moving_average(window)
            if avg:
                print(f"Moving averages: {[f'{x:.2f}' for x in avg]}")
            else:
                print("Not enough data")
        elif choice == '7':
            break
