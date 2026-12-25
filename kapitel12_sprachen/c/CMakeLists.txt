cmake_minimum_required(VERSION 3.16)
project(wache C)
include(FetchContent)
FetchContent_Declare(c_openhab_rest_client
  GIT_REPOSITORY https://github.com/Michdo93/c-openhab-rest-client.git
  GIT_TAG 2.0.0)
set(OPENHAB_BUILD_TESTS OFF CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(c_openhab_rest_client)
add_executable(wache wache.c)
target_link_libraries(wache PRIVATE openhab::rest_client)
