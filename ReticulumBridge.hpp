/*
 * WARNING! AUTO GENERATED FILE!
 * DONT CHANGE IT, USE 'python ino2cpp.py' INSTEAD!
 */
#ifndef _RNODE_FIRMWARE_CE_INO
#define _RNODE_FIRMWARE_CE_INO
#include <Arduino.h>

#include "Utilities.h"


#pragma region Function prototypes

void lora_receive(RadioInterface* radio);
inline void kiss_write_packet(int index);
inline void getPacketData(RadioInterface* radio, uint16_t len);
inline bool queue_packet(RadioInterface* radio, uint8_t index);
void ISR_VECT receive_callback(uint8_t index, int packet_size);
bool startRadio(RadioInterface* radio);
void stopRadio(RadioInterface* radio);
void update_radio_lock(RadioInterface* radio);
bool queue_full(RadioInterface* radio);
void flush_queue(RadioInterface* radio);
void pop_queue(RadioInterface* radio);
void transmit(RadioInterface* radio, uint16_t size);
void serial_callback(uint8_t sbyte);
bool medium_free(RadioInterface* radio);
void validate_status();
void tx_queue_handler(RadioInterface* radio);
void work_while_waiting();
void process_serial();
void sleep_now();
void button_event(uint8_t event, unsigned long duration);
void poll_buffers();
void serial_poll();
void buffer_serial();

#pragma endregion


#endif // _RNODE_FIRMWARE_CE_INO

