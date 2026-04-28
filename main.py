発電量 = 0
pin = 0

def on_forever():
    global 発電量
    発電量 = pins.analog_read_pin(AnalogPin.P0)
    basic.show_number(発電量)
    pins.analog_write_pin(AnalogPin.P1, 発電量)
basic.forever(on_forever)
