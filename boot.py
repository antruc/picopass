# Runs once at power-up, before USB connects: the only place where
# the USB drive can be disabled
import storage
import board, digitalio

btn1 = digitalio.DigitalInOut(board.GP15)
btn1.direction = digitalio.Direction.INPUT
btn1.pull = digitalio.Pull.UP

# Pull-up: value is True when the button is NOT pressed
# Hide the USB drive unless button 1 is held while plugging in (edit mode)
if btn1.value:
    storage.disable_usb_drive()
