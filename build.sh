#!/bin/sh
set -eu
# Run in this directory; place a compatible avr-gcc toolchain on PATH.
avr-gcc -mmcu=attiny406 -DF_CPU=1250000UL -Os -std=gnu11 -Wall -Wextra -Werror -ffunction-sections -fdata-sections -Wl,--gc-sections -o jewellery.elf main.c
avr-objcopy -O ihex -R .eeprom jewellery.elf jewellery.hex
avr-size jewellery.elf
