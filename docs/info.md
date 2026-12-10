<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

The design generates a 640 by 480 VGA signal and displays a bouncing 128 by 128 pixel Among Us bitmap. Its position advances once per frame and changes direction at the screen edges. Set UI0 high to tile the image across the screen. Set UI1 high to cycle the sprite color when it bounces; low selects white.

## How to test

Connect a TinyVGA PMOD and a compatible VGA display. Supply a 25.175 MHz clock, select the project, and pulse reset low. The image should move and bounce around the screen. Try UI0 and UI1 to select tile and color modes. The outputs follow the TinyVGA pinout: UO7 and UO3 carry horizontal and vertical sync, and the remaining six UO pins carry two bits for each color.

## External hardware

TinyVGA PMOD and a VGA monitor.

