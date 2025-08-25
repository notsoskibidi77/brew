#include <bits/stdc++.h>
using namespace std;


double dotProduct(const vector<double> &m, const vector<double> &n) {
    double scalarProduct = 0;
    for (int i = 0; i < m.size(); i++) {
        scalarProduct += m[i] * n[i];
    }
    return scalarProduct;
}


double binaryBipolar(double pt, double threshold) {
    return (pt > threshold) ? 1 : -1;
}


vector<double> scaleVector(double alpha, int output, const vector<double> &X) {
    vector<double> result(X.size());
    for (int i = 0; i < X.size(); i++) {
        result[i] = alpha * output * X[i];
    }
    return result;
}


vector<double> addVectors(const vector<double> &a, const vector<double> &b) {
    vector<double> result(a.size());
    for (int i = 0; i < a.size(); i++) {
        result[i] = a[i] + b[i];
    }
    return result;
}


void printVector(const vector<double> &v) {
    for (double val : v) cout<<val<<" ";
}


int main() {


    cout<<"==============Perceptron Training=============="<<endl;
    int n;
    cout<<"Enter height of matrix: ";
    cin >>n;


    vector<double> weight(n);
    cout<<"Enter Initial Weights: ";
    for (auto &w : weight) cin >>w;


    double alpha;
    cout<<"Enter alpha: ";
    cin >>alpha;


    double threshold;
    cout<<"Enter threshold: ";
    cin >>threshold;


    int numInputs;
    cout<<"Enter number of X vectors: ";
    cin >>numInputs;


    vector<double> currentWeight = weight;


    for (int i = 0; i < numInputs; i++) {
        vector<double> X(n);
        cout<<endl<<"Enter X"<<i + 1<<": ";
        for (auto &x : X) cin >>x;


        double d;
        cout<<"Enter d"<<i+1<<": ";
        cin >>d;


        double net = dotProduct(currentWeight, X);


        if (d == binaryBipolar(net, threshold)) {
            cout<<"No Update Required"<<endl;
            continue;
        }


        int output = binaryBipolar(net, threshold);


        cout<<"Net: "<<net<<endl;
        cout<<"Output: "<<output<<endl;


        currentWeight = addVectors(currentWeight, scaleVector(alpha, (d - binaryBipolar(net, threshold)), X));


        cout<<"W"<<i+2<<": ";
        printVector(currentWeight);
        cout<<endl;
    }


    cout<<endl<<"Final Weights: ";
    printVector(currentWeight);
    cout<<endl;


    return 0;
}
