def dotProd(weights, inputs):
    return sum([w * i for w, i in zip(weights, inputs)])

def scalarProd(temp, vec):
    return [temp*i for i in vec]

def binaryStep(x, thresh):
    return 1 if x >= thresh else 0

def addVector(oldw, deltaw):
    return [o + d for o, d in zip(oldw, deltaw)]

def main():
    weights = list(map(float, input("Enter initial weights: ").strip().split()))
    alpha = float(input("Enter alpha: "))
    thresh = float(input("Enter threshold: "))

    numinp = int(input("Enter number of inputs: "))
    currwt = weights()
    print()

    for i in range(numinp):
        inputs = list(map(float, input(f"Enter x{i + 1}: ")))
        net = dotProd(currwt, inputs)
        currwt = addVector(currwt, scalarProd(binaryStep(net, thresh), inputs))
        print(f"net: {net}\ncurrent weight: {currwt}")

    print(f"Final weight: {currwt}")

if __name__ == "__main__":
    main()