#include <iostream>
#include <openssl/opensslv.h>

int main() {
    std::cout << "Package A - Hello from C++!" << std::endl;
    std::cout << "OpenSSL Version: " << OPENSSL_VERSION_TEXT << std::endl;
    return 0;
}