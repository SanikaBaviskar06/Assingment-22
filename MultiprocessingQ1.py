import multiprocessing    #multiprocessing module use

def SumSquare(N):
    Sum =0

    for i in range(1, N + 1):
        Sum = Sum + (i * i)

    return Sum

def main():

    Data = [1000000, 2000000, 3000000, 4000000]   #input list

    p = multiprocessing.Pool()   #work in process

    result = p.map(SumSquare, Data)

    p.close()
    p.join()

    print(result)


if __name__ == "__main__":
    main()

