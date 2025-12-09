while (true) {
    basic.showIcon(IconNames.Confused)
}
basic.showLeds(`
    . . . . .
    . . . . .
    . . . . .
    . . . . .
    . . . . .
    `)
basic.forever(function () {
    while (false) {
        basic.showIcon(IconNames.Happy)
    }
    basic.showLeds(`
        . . . . .
        . . . . .
        . . . # .
        . . . # .
        . . . . #
        `)
})
