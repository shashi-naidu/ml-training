data = [10, 20, 30, 40, 50, 100]
mean = sum(data) / len(data)
median = sorted(data)[len(data)//2]
print(f"Mean: {mean}")
print(f"Median: {median}")