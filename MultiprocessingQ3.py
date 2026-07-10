from multiprocessing import Pool

def PrimeCount(n):
    count = 0

    for i in range(2, n + 1):
        flag = True

    for j in range(2, i):
        if i % j == 0:
            flag = False
            break

    if flag == True:
        count = count + 1

    return count

def main():

    Data = [100000, 20000, 30000, 40000]

    P =Pool()

    result = P.map(PrimeCount,  Data)

    P.close()
    P.join()

    for i in range(len(Data)):
        print("Prime Count between 1 and" , Data [i], "=", result[i])

if __name__ == "__main__":
    main()