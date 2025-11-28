# Utility functions

# Print binary size after build
function(print_size_of_target TARGET)
    # Find size program
    if(NOT DEFINED PICO_SIZE)
        find_program(PICO_SIZE arm-none-eabi-size)
        if(NOT PICO_SIZE)
            find_program(PICO_SIZE size)
        endif()
    endif()

    if(PICO_SIZE)
        add_custom_command(
            TARGET ${TARGET}
            POST_BUILD
            COMMAND ${PICO_SIZE} "$<TARGET_FILE:${TARGET}>"
            COMMENT "Target size:"
        )
    endif()
endfunction()

# Format target with clang-format
function(generate_format_target)
    foreach(FILE ${ARGV})
        list(APPEND FILES_LIST ${${FILE}})
    endforeach()

    add_custom_target(format
        COMMAND clang-format -style=file -i ${FILES_LIST} --verbose
        COMMENT "Formatting source files"
    )
endfunction()

# Lint target with clang-tidy
function(generate_lint_target)
    foreach(FILE ${ARGV})
        # Filter only project source files (not generated or SDK files)
        foreach(SRC ${${FILE}})
            # Only include files from src/ and tests/ directories
            string(FIND "${SRC}" "${CMAKE_SOURCE_DIR}/src" IS_SRC)
            string(FIND "${SRC}" "${CMAKE_SOURCE_DIR}/tests" IS_TEST)

            if(NOT IS_SRC EQUAL -1 OR NOT IS_TEST EQUAL -1)
                list(APPEND FILTERED_FILES ${SRC})
            endif()
        endforeach()
    endforeach()

    if(NOT FILTERED_FILES)
        message(STATUS "No source files to lint")
        return()
    endif()

    add_custom_target(lint
        COMMAND clang-tidy
            --system-headers=false
            --header-filter="${CMAKE_SOURCE_DIR}/.*"
            -p ${CMAKE_BINARY_DIR}
            --extra-arg=--target=arm-none-eabi
            --extra-arg=-mcpu=cortex-m0plus
            --extra-arg=-mthumb
            --extra-arg=-I/usr/lib/arm-none-eabi/include/c++/13.2.1
            --extra-arg=-I/usr/lib/arm-none-eabi/include/c++/13.2.1/arm-none-eabi
            --extra-arg=-I/usr/lib/arm-none-eabi/include
            --extra-arg=-I/usr/lib/gcc/arm-none-eabi/13.2.1/include
            ${FILTERED_FILES}
        COMMENT "Running clang-tidy on project files"
    )

    add_custom_target(lint_fix
        COMMAND clang-tidy
            --system-headers=false
            --header-filter="${CMAKE_SOURCE_DIR}/.*"
            -p ${CMAKE_BINARY_DIR}
            --extra-arg=--target=arm-none-eabi
            --extra-arg=-mcpu=cortex-m0plus
            --extra-arg=-mthumb
            --extra-arg=-I/usr/lib/arm-none-eabi/include/c++/13.2.1
            --extra-arg=-I/usr/lib/arm-none-eabi/include/c++/13.2.1/arm-none-eabi
            --extra-arg=-I/usr/lib/arm-none-eabi/include
            --extra-arg=-I/usr/lib/gcc/arm-none-eabi/13.2.1/include
            --fix
            ${FILTERED_FILES}
        COMMENT "Running clang-tidy with fixes on project files"
    )
endfunction()

# Generate test_all target
function(generate_test_all_target)
    foreach(FILE ${ARGV})
        get_filename_component(TEST_NAME ${FILE} NAME_WLE)
        list(APPEND TEST_TARGETS ${TEST_NAME})
    endforeach()

    add_custom_target(test_all
        COMMAND ${CMAKE_MAKE_PROGRAM} ${TEST_TARGETS}
        COMMENT "Building all tests"
    )
endfunction()
