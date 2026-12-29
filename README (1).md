# ATtiny406 firmware

The two boards share the pin map. Only one LED should conduct at a time. Never enable all six outputs together.

## Fixture test

Use the **LED-walk.hex** image on a current-limited 3.0 V bench supply, with the cell removed. Flash and verify over UPDI. Leave the oscillator at its 20 MHz factory selection and keep the programming pin enabled. An unmodified reset prescaler gives about 3.33 MHz. Start with 15 mA supply compliance and stop if the rail collapses or the DUT heats up.

Watch for D1 through D30 in order, about six steps per second. Hold SW1 to pause between steps with the LEDs off. Release to continue. The first reference sits at the top of each board. The snowflake walks five positions per arm. The Trishul walks clockwise. Compare each step with the assembly drawing and LED map. Test every part for polarity, brightness and ghosting.

This diagnostic has continuous CPU activity. Use it only on the bench. Its Python generator emits the listing and HEX and runs a small instruction decoder to check the I/O sequence. This is a separate fixture program and does not implement the six effects. It has no fuse records or battery management. It has not run on a physical board.

## Six-mode application

Build **main.c** with an AVR toolchain that supports the ATtiny406 and its device pack. On Windows run the included build.ps1 from PowerShell. Optionally supply -ToolBin with the path to the AVR toolchain bin directory. On Linux use sh build.sh with the AVR tools on PATH. Review the size, program jewellery.hex and verify the readback before disconnecting external power. Only then insert the cell, positive face toward the clip.

A short press advances the mode. Hold for roughly 0.75 seconds to go to sleep. Release, then press again to wake. The six modes use the same ordered LED numbers on both boards. Ring and arm patterns map to interleaved points and groups of five on the round design. The 2.65 V estimate uses the nominal 1.1 V reference. Characterize that threshold on each build and record loaded voltage separately. No runtime or cut-off accuracy is guaranteed.

The application source incorporates explicit LED blanking, shorter pulses, input-buffer setup, button event clearing and a wake sequence. It has not been linked with AVR GCC or tested on hardware. Validate the timing, button, wake current and brightness before release. The supplied diagnostic HEX cannot replace the application.
