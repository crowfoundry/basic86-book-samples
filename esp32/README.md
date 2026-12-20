# ESP32 · Night of Inventions

[Watch the experiment](https://crowfoundry.com/basic86/esp32/) · [Open the virtual workbench](https://basic86.crowfoundry.com/course/microcontrollers/en/) · [Browse the chapter index](INDEX.md)

Emil wants the lamp to stay on. Nora wants to know how he can prove it. This folder contains their C and Arduino-style C++ programs, starter tasks and worked answers.

### A first experiment

1. Open [the blinking light](examples/ch04_ex1.ino) and the workbench. Choose the blinking light sketch with its lamp connected to virtual GPIO4.
2. Locate the first `delay(200)` following the HIGH write. Predict which part of the blink will get longer.
3. Replace that first 200 with 500 and run the sketch again. Look at the HIGH and LOW times beside GPIO4. Compare the measured intervals with your prediction.
4. Restore the first delay. Change the second one. Explain the difference to someone who did not see your edit.

### Finding a file

Book chapters include two opening chapters. The first workshop unit is M01 in chapter 3. Files named `chNN_exM` are the book listings. The separate `workbench/` directory holds the simulator’s 38 prepared projects with their circuit annotations. A prepared project may differ from the worked example in the story.

Files ending in `.ino` use the Arduino-style teaching subset. The `.c` examples use the C subset. Keep the matching `modules/reading.h` and `modules/reading.c` beside a project that includes them. Lines beginning with `B86-` describe virtual parts or supporting files to the workbench. Start from the matching circuit before running a program. A HIGH reading alone cannot tell you whether the lamp is wired correctly.

### Moving to hardware

The workbench is a functional simulation. The board helpers, virtual displays, timing, radio partners and task scheduler belong to the lessons. Some calls are specific to BASIC_86. This is not a flashable firmware distribution. For physical hardware, work with an adult, consult the official documentation for the exact board and adapt the pin mapping and libraries first.

The [sample license](../LICENSE) allows personal study and classroom use.
