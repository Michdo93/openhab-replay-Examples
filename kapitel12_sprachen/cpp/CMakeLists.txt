cmake_minimum_required(VERSION 3.16)
project(wache CXX)
set(CMAKE_CXX_STANDARD 17)
include(FetchContent)
FetchContent_Declare(cpp_openhab_rest_client
  GIT_REPOSITORY https://github.com/Michdo93/cpp-openhab-rest-client.git
  GIT_TAG 2.0.0)
set(OPENHAB_BUILD_TESTS OFF CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(cpp_openhab_rest_client)
add_executable(wache wache.cpp)
target_link_libraries(wache PRIVATE openhab::rest_client_cpp)
