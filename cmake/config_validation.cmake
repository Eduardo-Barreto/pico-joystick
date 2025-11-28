# Configuration and validation

# Board configuration
if(NOT DEFINED PICO_BOARD)
    set(PICO_BOARD "pico_w" CACHE STRING "Pico board type (pico, pico_w)")
endif()

# Build type
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Release" CACHE STRING "Build type (Debug, Release, RelWithDebInfo, MinSizeRel)")
endif()

# Flash tool configuration
if(NOT DEFINED PICOTOOL_PATH)
    set(PICOTOOL_PATH "$ENV{HOME}/pico/picotool/build/picotool" CACHE STRING "Path to picotool")
endif()

if(NOT DEFINED USBIPD_BUSID)
    set(USBIPD_BUSID "1-3" CACHE STRING "USB bus ID for WSL usbipd")
endif()

# Flash WSL mode (use option for boolean)
option(FLASH_WSL_MODE "Enable WSL usbipd management for flash targets" ON)

# USB stdio configuration
if(NOT DEFINED ENABLE_USB_STDIO)
    set(ENABLE_USB_STDIO ON CACHE BOOL "Enable USB stdio output")
endif()

if(NOT DEFINED ENABLE_UART_STDIO)
    set(ENABLE_UART_STDIO OFF CACHE BOOL "Enable UART stdio output")
endif()

# Validation
message(STATUS "Configuration:")
message(STATUS "  Board: ${PICO_BOARD}")
message(STATUS "  Build Type: ${CMAKE_BUILD_TYPE}")
message(STATUS "  USB stdio: ${ENABLE_USB_STDIO}")
message(STATUS "  UART stdio: ${ENABLE_UART_STDIO}")

if(FLASH_WSL_MODE)
    message(STATUS "  Flash mode: WSL (usbipd busid: ${USBIPD_BUSID})")
else()
    message(STATUS "  Flash mode: Native")
endif()

# Validate board type
if(NOT PICO_BOARD MATCHES "^(pico|pico_w|pico2)$")
    message(WARNING "Unknown PICO_BOARD: ${PICO_BOARD}. Valid options: pico, pico_w, pico2")
endif()
