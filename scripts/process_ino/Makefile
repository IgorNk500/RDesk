# Makefile target for process_ino.py
# Prototypes and header generator for .ino files
SCRIPT_PROCESS_INO := scripts/process_ino

ROOT              ?= ../..
PYTHON            ?= python
PROJECT           ?= ReticulumBridge
MAIN_SOURCE_INO   ?= RNode_Firmware_CE.ino
OUTPUT_SOURCE_CPP := $(PROJECT).cpp
OUTPUT_HEADER_HPP := $(PROJECT).hpp

MAIN_SOURCE_INO_LOCAL_INCLUDES := Utilities.h

ifndef DEBUG
D ?= @
else
D ?=
endif

# Convert .ino to .cpp
INO2CPP_ARGS ?=
ino2cpp_%:
	$(D)$(PYTHON) $(SCRIPT_PROCESS_INO)/process_ino.py $(INO2CPP_ARGS) $*

# Syncronize RNode_Firmware.ino after git merging
sync_src:
	$(D)$(PYTHON) $(SCRIPT_PROCESS_INO)/process_ino.py --include $(MAIN_SOURCE_INO_LOCAL_INCLUDES) -o $(OUTPUT_SOURCE_CPP) -H $(OUTPUT_HEADER_HPP) $(MAIN_SOURCE_INO)

# Aliases
syncsrc: sync_src
sync_rnode: sync_src
syncrnode: sync_src


.PHONY += ino2cpp_% sync_src syncsrc sync_rnode syncrnode