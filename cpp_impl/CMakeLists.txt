cmake_minimum_required(VERSION 3.16)

project(cpp_impl LANGUAGES CXX)

add_executable(cpp_impl main.cpp)
target_compile_features(cpp_impl PRIVATE cxx_std_17)
