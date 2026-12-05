# Reticulum Bridge Makefile
# Use for fast setup, build and version change

ifndef DEBUG
D := @
else
D :=
endif

######################
# Project information
## Project name
PROJECT        ?= ReticulumBridge

## Version for version changer. Change this version, not in platformio.ini
VERSION        ?= 0.1

## Path to PlatformIO configuration file
PLATFORMIO_INI ?= platformio.ini

## PlatformIO configuration file encoding (for set_version)
PLATFORMIO_INI_ENCODING ?= utf-8

## Project dir
ROOT           ?= .

## Original source file for Arduino IDE
MAIN_SOURCE_INO := RNode_Firmware_CE.ino

ifndef PIO
######################
# PlatformIO
ifdef USE_PYTHON
# Access PIO via Python module
PYTHON ?= python
PIO := $(PYTHON) -m platformio
else
PIO := pio
endif # USE_PYTHON

endif # PIO

######################
# Includes
## Base include
include scripts/Makefile

######################
# Targets
all: build
make: build

# Build all environments
build: set_version
	$(D)$(PIO) run
	@echo "$@: build completed for $(PROJECT)"

	@echo ""
	@echo "$@: all environments built"


# Build only one environment
env_%: set_version
	$(D)$(PIO) run -e $*
	@echo "$@: build completed for $*"


######################
# Non-file targets
.PHONY: all make build set_version change_version env_% ino2cpp_% sync_src syncsrc sync_rnode syncrnode