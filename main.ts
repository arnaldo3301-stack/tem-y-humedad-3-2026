/**
 * --- CONFIGURACIÓN INICIAL ---
 */
// --- BOTÓN A: PRUEBA MANUAL ---
input.onButtonPressed(Button.A, function () {
    // Activa el pin P0 manualmente por 2 segundos
    pins.digitalWritePin(DigitalPin.P0, 1)
    basic.showIcon(IconNames.Yes)
    basic.pause(2000)
    pins.digitalWritePin(DigitalPin.P0, 0)
    basic.clearScreen()
})
// --- BOTÓN B: VER TEMPERATURA ACTUAL ---
input.onButtonPressed(Button.B, function () {
    // Lee el sensor interno de la micro:bit
    temp_actual = input.temperature()
    basic.showNumber(temp_actual)
})
let temperatura = 0
let temp_actual = 0
let umbral_riego = 30
// Grados para activar el riego
basic.showIcon(IconNames.Happy)
music.play(music.stringPlayable("C5 B C5 B C5 - - - ", 120), music.PlaybackMode.UntilDone)
basic.clearScreen()
// --- BUCLE PRINCIPAL (CONTROL AUTOMÁTICO) ---
basic.forever(function () {
    // 1. Leer temperatura (usamos el sensor interno por precisión)
    temperatura = input.temperature()
    // 2. Mostrar gráfico de barras en los LEDs (progreso hacia los 30°C)
    led.plotBarGraph(
    temperatura,
    umbral_riego
    )
    // 3. Lógica de control
    if (temperatura >= umbral_riego) {
        // ACTIVAR RIEGO
        pins.digitalWritePin(DigitalPin.P0, 1)
        // Señal al Arduino
        music.ringTone(262)
        // Alerta sonora
        basic.pause(500)
        // Mantiene el tono brevemente
        music.stopAllSounds()
    } else {
        // APAGAR RIEGO
        pins.digitalWritePin(DigitalPin.P0, 0)
        music.stopAllSounds()
    }
    // Pausa de estabilidad (evita que el procesador trabaje de más)
    basic.pause(1000)
})
