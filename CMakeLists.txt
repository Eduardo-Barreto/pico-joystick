cmake_minimum_required(VERSION 3.13)

set(CMAKE_C_STANDARD 23 CACHE STRING "C language standard")
set(CMAKE_CXX_STANDARD 23 CACHE STRING "C++ language standard")
set(CMAKE_C_STANDARD_REQUIRED ON CACHE BOOL "Require C standard compliance")
set(CMAKE_CXX_STANDARD_REQUIRED ON CACHE BOOL "Require C++ standard compliance")
set(CMAKE_EXPORT_COMPILE_COMMANDS ON CACHE BOOL "Generate compile_commands.json")

# Add cmake modules directory
list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")

# Load configuration and utilities
include(config_validation)
include(utilities)

# Setup Pico board and SDK
include(pico_setup)

# Project configuration
set(PROJECT_NAME pico_joystick)
project(${PROJECT_NAME} C CXX ASM)

# Initialize SDK
pico_sdk_init()

###############################################################################
## Include directories
###############################################################################

include_directories(
    ${CMAKE_CURRENT_SOURCE_DIR}/include
    ${CMAKE_CURRENT_SOURCE_DIR}/config
)

###############################################################################
## Source files
###############################################################################

file(GLOB_RECURSE FORMAT_SOURCES CONFIGURE_DEPENDS "src/*.cpp" "tests/*.cpp")
file(GLOB_RECURSE FORMAT_HEADERS CONFIGURE_DEPENDS "include/*.h" "include/*.hpp" "config/*.hpp")
file(GLOB_RECURSE TEST_SOURCES CONFIGURE_DEPENDS "tests/*.cpp")

generate_format_target(FORMAT_SOURCES FORMAT_HEADERS)
generate_lint_target(FORMAT_SOURCES)

###############################################################################
## Main executable
###############################################################################

add_executable(${PROJECT_NAME}
    src/main.cpp
    src/adc_reader.cpp
    src/button_reader.cpp
    src/packet_sender.cpp
)

pico_enable_stdio_usb(${PROJECT_NAME} ${ENABLE_USB_STDIO})
pico_enable_stdio_uart(${PROJECT_NAME} ${ENABLE_UART_STDIO})

target_link_libraries(${PROJECT_NAME}
    pico_stdlib
    pico_cyw43_arch_none
    pico_bootsel_via_double_reset
    hardware_adc
)

pico_add_extra_outputs(${PROJECT_NAME})
print_size_of_target(${PROJECT_NAME})

###############################################################################
## Targets (flash, serial, etc)
###############################################################################

include(targets)
add_pico_flash_target(${PROJECT_NAME})

###############################################################################
## Test executables
###############################################################################

foreach(TEST_FILE ${TEST_SOURCES})
    get_filename_component(TEST_NAME ${TEST_FILE} NAME_WLE)

    add_executable(${TEST_NAME} EXCLUDE_FROM_ALL
        ${TEST_FILE}
    )

    pico_enable_stdio_usb(${TEST_NAME} ${ENABLE_USB_STDIO})
    pico_enable_stdio_uart(${TEST_NAME} ${ENABLE_UART_STDIO})

    target_link_libraries(${TEST_NAME}
        pico_stdlib
        pico_cyw43_arch_none
        pico_bootsel_via_double_reset
        hardware_adc
    )

    pico_add_extra_outputs(${TEST_NAME})
    print_size_of_target(${TEST_NAME})

    # Add flash target for each test
    add_pico_flash_target(${TEST_NAME})
endforeach()

generate_test_all_target(${TEST_SOURCES})
