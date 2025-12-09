while True:
    basic.show_icon(IconNames.CONFUSED)
basic.show_leds("""
    . . . . .
    . . . . .
    . . . . .
    . . . . .
    . . . . .
    """)

def on_forever():
    while False:
        basic.show_icon(IconNames.HAPPY)
    basic.show_leds("""
        . . . . .
        . . . . .
        . . . # .
        . . . # .
        . . . . #
        """)
basic.forever(on_forever)
