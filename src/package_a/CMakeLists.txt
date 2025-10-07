cmake_minimum_required(VERSION 3.12)
project(package_a)

set(CMAKE_CXX_STANDARD 17)

find_package(OpenSSL REQUIRED)

add_executable(package_a src/main.cpp)
target_link_libraries(package_a OpenSSL::SSL OpenSSL::Crypto)