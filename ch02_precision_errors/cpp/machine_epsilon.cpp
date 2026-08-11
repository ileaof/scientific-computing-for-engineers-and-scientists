// Chapter 2 - Machine epsilon. Build: g++ -O2 -std=c++20 machine_epsilon.cpp -o machine_epsilon
#include <limits>
#include <iostream>
int main() {
    std::cout << "eps double: " << std::numeric_limits<double>::epsilon() << '\n';
    std::cout << "eps float : " << std::numeric_limits<float>::epsilon()  << '\n';
}
