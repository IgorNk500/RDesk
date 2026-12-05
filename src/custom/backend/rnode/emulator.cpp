/* backend/rnode/emulator.cpp
 * RNode protocol realization via KISS protocol and NimBLE library
 *
 * KISS - Keep It Simple, Stupid
 */
#include "emulator.hpp"

#include <Arduino.h>
#include <NimBLEDevice.h>

#include <config.h>
#include <rnode/kiss.h>
#include <rnode/nus.h>
#include <rnode/commands.h>

#pragma region Globals
static NimBLEServer* bleServer                 = nullptr;
static NimBLECharacteristic* bleCharacteristic = nullptr;

static bool deviceConnected = false;
static bool radioEnabled    = false;

static void (*log)(const char*); // Logging function

#pragma endregion

#pragma region KISS parser

// Variables
static uint8_t kissBuffer[KISS_BUFFER_SIZE];
static size_t  kissBufferIndex = 0;
static bool    kiss_inFrame = false;
static bool    kiss_escapeNext = false;

// Send data via KISS protocol
static void kiss_sendFrame(RNodeCommand command, const uint8_t* payload, size_t payload_len) {
    if (!deviceConnected || bleCharacteristic == nullptr) return;

    uint8_t frame[600];
    size_t idx = 0;
    frame[idx++] = FEND;
    frame[idx++] = (uint8_t)command;

    for (size_t i = 0; i < payload_len; i++) {
        uint8_t b = payload[i];
        if (b == FEND) {
            frame[idx++] = FESC;
            frame[idx++] = TFEND;
        } else if (b == FESC) {
            frame[idx++] = FESC;
            frame[idx++] = TFESC;
        } else {
            frame[idx++] = b;
        }
    }
    frame[idx++] = FEND;

    bleCharacteristic->setValue(frame, idx);
    bleCharacteristic->notify(); // Send
}



#pragma endregion