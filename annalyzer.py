import numpy as np


def main():
    n = int(input().strip())
    elements = list(map(int, input().strip().split()))[:n]

    arr = np.array(elements)

    maximum = np.max(arr)
    minimum = np.min(arr)
    mean = np.mean(arr)
    odd_index_elements = arr[1::2]
    plus_five = arr + 5

    print(f"Max: {maximum}")
    print(f"Min: {minimum}")
    print(f"Mean: {mean:.2f}")
    print("Elements at odd indices (1, 3, 5, ...):", odd_index_elements)
    print("Array after adding 5:", plus_five)


if __name__ == "__main__":
    main()
