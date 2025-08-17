cmake_minimum_required(VERSION 3.18)
project(c_kernel_example C)

add_library(example SHARED csrc/example.c)

install(TARGETS example
    LIBRARY DESTINATION c_kernel_example
)
