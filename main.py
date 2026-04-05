"""

--- CONFIGURACIÓN INICIAL ---

"""
# --- BOTÓN A: PRUEBA MANUAL ---

def on_button_pressed_a():
    # Activa el pin P0 manualmente por 2 segundos
    pins.digital_write_pin(DigitalPin.P0, 1)
    basic.show_icon(IconNames.YES)
    basic.pause(2000)
    pins.digital_write_pin(DigitalPin.P0, 0)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

# --- BOTÓN B: VER TEMPERATURA ACTUAL ---

def on_button_pressed_b():
    global temp_actual
    # Lee el sensor interno de la micro:bit
    temp_actual = input.temperature()
    basic.show_number(temp_actual)
input.on_button_pressed(Button.B, on_button_pressed_b)

temperatura = 0
temp_actual = 0
umbral_riego = 30
# Grados para activar el riego
basic.show_icon(IconNames.HAPPY)
music.play(music.string_playable("C5 B C5 B C5 - - - ", 120),
    music.PlaybackMode.UNTIL_DONE)
basic.clear_screen()
# --- BUCLE PRINCIPAL (CONTROL AUTOMÁTICO) ---

def on_forever():
    global temperatura
    # 1. Leer temperatura (usamos el sensor interno por precisión)
    temperatura = input.temperature()
    # 2. Mostrar gráfico de barras en los LEDs (progreso hacia los 30°C)
    led.plot_bar_graph(temperatura, umbral_riego)
    # 3. Lógica de control
    if temperatura >= umbral_riego:
        # ACTIVAR RIEGO
        pins.digital_write_pin(DigitalPin.P0, 1)
        # Señal al Arduino
        music.ring_tone(262)
        # Alerta sonora
        basic.pause(500)
        # Mantiene el tono brevemente
        music.stop_all_sounds()
    else:
        # APAGAR RIEGO
        pins.digital_write_pin(DigitalPin.P0, 0)
        music.stop_all_sounds()
    # Pausa de estabilidad (evita que el procesador trabaje de más)
    basic.pause(1000)
basic.forever(on_forever)
