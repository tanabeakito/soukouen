let 発電量 = 0
let pin = 0
basic.forever(function () {
    発電量 = pins.analogReadPin(AnalogPin.P0)
    basic.showNumber(発電量)
    pins.analogWritePin(AnalogPin.P1, 発電量)
})
