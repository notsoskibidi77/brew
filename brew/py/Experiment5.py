import math

def dotproduct(weights, inputs):
    return sum([w*i for w, i in zip(weights, inputs)])

def scalarprod(temp, vec):
    return [temp*i for i in vec]

def continuousbipolar(x, thresh):
    return (2/(1 + math.exp(-thresh * x))) - 1

def addvector(oldw, deltaw):
    return [o + d for o, d in zip(oldw, deltaw)]

def main():
    weights = list(map(float, input("Enter initial weights: ").strip().split()))
    alpha = float(input("Enter alpha: "))
    thresh = float(input("Enter threshold: "))

    numInputs = int(input("Enter number of inputs: "))
    currentwt = weights
    print()

    for i in range(numInputs):
        inputs = list(map(float, input(f"Enter x{i+1}: ").strip().split()))
        net = dotproduct(currentwt, inputs)
        fnet = continuousbipolar(net, thresh)
        fdash = 0.5 * (1 - (fnet * fnet))
        print(f"net: {net}\nf(net): {fnet}\nf'(net): {fdash}")
        d = float(input(f"Enter d{i + 1}: "))
        currentwt = addvector(scalarprod((alpha * (d - fnet) * fdash), inputs), currentwt)
        print(f"Updated weight: {currentwt}")

    print(f"Final weight: {currentwt}")


if __name__ == "__main__":
    main()