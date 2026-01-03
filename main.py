import time
import sys
import matplotlib.pyplot as plt

def reverse_string_iterative(s):
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result


def reverse_string_recursive(s):
    if len(s) <= 1:
        return s
    return reverse_string_recursive(s[1:]) + s[0]


def collect_running_time():
    sys.setrecursionlimit(30000)

    input_sizes = [10, 100, 500, 1000, 2000, 5000]
    iterative_times = []
    recursive_times = []

    for n in input_sizes:
        test_string = "A" * n

        start = time.time()
        reverse_string_iterative(test_string)
        iterative_times.append(time.time() - start)

        start = time.time()
        reverse_string_recursive(test_string)
        recursive_times.append(time.time() - start)

    return input_sizes, iterative_times, recursive_times


def show_graph(sizes, iter_times, rec_times):
    plt.figure()
    plt.plot(sizes, iter_times, marker='o', label='Iteratif')
    plt.plot(sizes, rec_times, marker='o', label='Rekursif')
    plt.xlabel("Ukuran Input (n)")
    plt.ylabel("Waktu Eksekusi (detik)")
    plt.title("Perbandingan Running Time Algoritma Pembalikan String")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":

    input_string = "INFORMATIKA"
    print("Input String  :", input_string)
    print("Hasil Iteratif:", reverse_string_iterative(input_string))
    print("Hasil Rekursif:", reverse_string_recursive(input_string))
    print()

    sizes, iter_times, rec_times = collect_running_time()

    print("Ukuran Input | Iteratif (detik) | Rekursif (detik)")
    print("-" * 45)
    for i in range(len(sizes)):
        print(f"{sizes[i]:12} | {iter_times[i]:15.6f} | {rec_times[i]:15.6f}")

    show_graph(sizes, iter_times, rec_times)