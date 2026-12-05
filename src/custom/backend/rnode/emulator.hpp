/* backend/rnode/emulator.hpp: header for backend/rnode/emulator.cpp
 * RNode protocol emulation via KISS protocol and NimBLE library
 *
 * KISS - Keep It Simple, Stupid
 */
#ifndef _RNODE_EMULATOR
#define _RNODE_EMULATOR
#include <devices/ebyte_e32.h>

#ifndef EXTERN
#define EXTERN extern
#endif

// LoRa driver
EXTERN EByte_E32 lora; // from main.cpp

// Control and info functions
namespace RNode {

EXTERN bool isDeviceConnected();
EXTERN bool getRadioState();

// Configure logging function
EXTERN void setLogFunction(void (*logger)(const char*));

// Init devices and BLE callbacks
EXTERN void begin();

}

#endif // _RNODE_EMULATOR