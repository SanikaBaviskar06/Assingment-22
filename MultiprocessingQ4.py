from multiprocessing import Pool
import time

def SumPower(N):
    total = 0

    for i in range(1, N +1):
        total = total + (i ** 5)

    print("N =" , N)
    print("Sum =", total)
    print()


if __name__ == "__main__":

    Data = [1000000, 2000000, 3000000, 4000000]

    start = time.time()

    p = Pool()

    p.map(SumPower, Data)

    p.close()
    p.join()

    end = time.time()

    print("Total Execution Time :", end -start, "seconds")
