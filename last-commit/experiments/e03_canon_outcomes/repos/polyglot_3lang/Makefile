CC ?= gcc
CFLAGS ?= -O2 -Wall -Wextra -std=c11

.PHONY: all build test clean

all: build

build: c_core/tier_calc

c_core/tier_calc: c_core/tier_calc.c
	$(CC) $(CFLAGS) -o c_core/tier_calc c_core/tier_calc.c

test: build
	pytest -q

clean:
	rm -f c_core/tier_calc c_core/.tier_calc.sha256
