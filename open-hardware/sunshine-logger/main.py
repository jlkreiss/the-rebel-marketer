# SPDX-License-Identifier: MIT
"""Two-channel raw VEML7700 bench recorder for Pico/RP2040."""
ADDR = 0x10
CONF = (0b10 << 11) | (0b1100 << 6)
MAX = 0xffff
HEADER = "time_ms,a_raw,b_raw,a_state,b_state,read_span_ms,gain,integration_ms"

def setup(bus):
    bus.writeto_mem(ADDR, 0x00, CONF.to_bytes(2, "little"))
    bus.writeto_mem(ADDR, 0x03, b"\x00\x00")

def measure(bus):
    try:
        data = bus.readfrom_mem(ADDR, 0x04, 2)
        value = data[0] | (data[1] << 8)
    except (OSError, IndexError):
        return "", "read_error"
    return value, "full_scale" if value == MAX else "ok"

def row(t, span, a, b):
    return "{},{},{},{},{},{},0.125,25".format(t, a[0], b[0], a[1], b[1], span)

def run():
    from machine import Pin, I2C
    from time import ticks_ms, ticks_diff, sleep_ms
    a = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
    b = I2C(1, sda=Pin(6), scl=Pin(7), freq=100000)
    for label, bus in (("A", a), ("B", b)):
        try:
            setup(bus)
        except OSError:
            raise RuntimeError("Cannot configure sensor " + label)
    sleep_ms(150)
    previous = ticks_ms()
    elapsed = 0
    print(HEADER)
    while True:
        t = ticks_ms()
        elapsed += ticks_diff(t, previous)
        previous = t
        av, bv = measure(a), measure(b)
        print(row(elapsed, ticks_diff(ticks_ms(), t), av, bv))
        sleep_ms(980)

if __name__ == "__main__":
    run()
