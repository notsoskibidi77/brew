#include <bits/stdc++.h>
using namespace std;

double net(vector<double> &v, vector<double> &w) {  //dotproduct
    int n = v.size();
    double k = 0;
    for(int i = 0; i < n; i++) {
        k += v[i]*w[i];
    }
    return k;
}

double fnet(double lambda, double net) { //output
    return (2/(1 + exp(-lambda * net))) - 1;
}

double derivative(double fnet) {
    return 0.5 * (1 - fnet*fnet);
}

vector<double> activation(double constant, double desire, double output, double derivative, vector<double> &x, vector<double> &w) {
    int m = w.size();
    vector<double> w2(m);
    for(int i = 0; i < m; i++) {
        w2[i] = (constant * (desire - output) * derivative * x[i]) + w[i];
    }
    return w2;
}

int main() {
    double lambda;
    cout << "enter the threshold(lambda): ";
    cin >> lambda;

    int n;
    cout << endl << "enter the number of inputs: ";
    cin >> n;

    int m;
    cout << endl << "enter the size of inputs: ";
    cin >> m;

    vector<double> weights(m);
    cout << "enter the weights: ";
    for(auto &i : weights) cin >> i;
    cout << endl;

    vector<double> d(n);
    cout << "enter the desired outputs: ";
    for(auto &i : d) cin >> i;

    double constant;
    cout << endl << "enter the constant: ";
    cin >> constant;

    for(int i = 0; i < n; i++) {
        vector<double> input(m);
        cout << "enter the values of x" << i+1 << ": ";
        for(int j = 0; j < m; j++) {
            cin >> input[j];
        }
        cout << endl;

        double nett = net(input, weights);
        double output = fnet(lambda, nett);
        double deri = derivative(output);

        weights = activation(constant, d[i], output, deri, input, weights);

        cout << "net" << i+1 << ": " << nett << endl;
        cout << "o" << i+1 << ": " << output << endl;
        cout << "f'net" << i+1 << ": " << deri << endl;
        cout << "w" << i+2 << ": ";
        for(auto j : weights) cout << j << " ";
        cout << endl;       
    }

    // for(auto i : weights) cout << i << " ";
    cout << endl;
}
