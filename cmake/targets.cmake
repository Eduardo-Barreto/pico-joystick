# Flash targets for uploading to Pico

function(add_pico_flash_target TARGET)
    # Determine target suffix (empty for main project, _TARGET for tests)
    if("${TARGET}" STREQUAL "${PROJECT_NAME}")
        set(TARGET_SUFFIX "")
    else()
        set(TARGET_SUFFIX "_${TARGET}")
    endif()

    if(FLASH_WSL_MODE)
        # WSL mode: manage usbipd attach/detach
        add_custom_target(flash${TARGET_SUFFIX}
            COMMAND ${CMAKE_COMMAND} -E echo "[WSL] Attaching device..."
            COMMAND powershell.exe -Command "usbipd attach --wsl --busid ${USBIPD_BUSID}" || true
            COMMAND ${CMAKE_COMMAND} -E sleep 1

            COMMAND ${CMAKE_COMMAND} -E echo "Rebooting to BOOTSEL..."
            COMMAND sudo ${PICOTOOL_PATH} reboot -f -u || ${CMAKE_COMMAND} -E echo "Already in BOOTSEL"
            COMMAND ${CMAKE_COMMAND} -E sleep 1

            COMMAND ${CMAKE_COMMAND} -E echo "[WSL] Re-attaching after reboot..."
            COMMAND powershell.exe -Command "usbipd attach --wsl --busid ${USBIPD_BUSID}" || true
            COMMAND ${CMAKE_COMMAND} -E sleep 1

            COMMAND ${CMAKE_COMMAND} -E echo "Flashing ${TARGET}.uf2..."
            COMMAND sudo ${PICOTOOL_PATH} load -x ${CMAKE_CURRENT_BINARY_DIR}/${TARGET}.uf2

            COMMAND ${CMAKE_COMMAND} -E echo "Flash complete!"
            DEPENDS ${TARGET}
            COMMENT "Flashing ${TARGET} to Pico (WSL mode)"
        )
    else()
        # Native mode: direct USB access
        add_custom_target(flash${TARGET_SUFFIX}
            COMMAND ${CMAKE_COMMAND} -E echo "Rebooting to BOOTSEL..."
            COMMAND sudo ${PICOTOOL_PATH} reboot -f -u || ${CMAKE_COMMAND} -E echo "Already in BOOTSEL"
            COMMAND ${CMAKE_COMMAND} -E sleep 1

            COMMAND ${CMAKE_COMMAND} -E echo "Flashing ${TARGET}.uf2..."
            COMMAND sudo ${PICOTOOL_PATH} load -x ${CMAKE_CURRENT_BINARY_DIR}/${TARGET}.uf2

            COMMAND ${CMAKE_COMMAND} -E echo "Flash complete!"
            DEPENDS ${TARGET}
            COMMENT "Flashing ${TARGET} to Pico"
        )
    endif()
endfunction()

# Serial monitor target
if(FLASH_WSL_MODE)
    add_custom_target(serial
        COMMAND ${CMAKE_COMMAND} -E echo "[WSL] Attaching serial device..."
        COMMAND powershell.exe -Command "usbipd attach --wsl --busid ${USBIPD_BUSID}" || true
        COMMAND ${CMAKE_COMMAND} -E sleep 1
        COMMAND ${CMAKE_COMMAND} -E echo "Opening serial monitor on /dev/ttyACM0..."
        COMMAND ${CMAKE_COMMAND} -E echo "Press Ctrl+C to exit"
        COMMAND cat /dev/ttyACM0
        COMMENT "Open USB serial monitor (WSL mode)"
    )
else()
    add_custom_target(serial
        COMMAND ${CMAKE_COMMAND} -E echo "Opening serial monitor on /dev/ttyACM0..."
        COMMAND ${CMAKE_COMMAND} -E echo "Press Ctrl+C to exit"
        COMMAND cat /dev/ttyACM0
        COMMENT "Open USB serial monitor"
    )
endif()
