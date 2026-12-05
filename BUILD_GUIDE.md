# Bridge Runner build guide

Bridge Runner is a **bench-test prototype** for manual vertical takeoff and hover. One 6-inch propeller provides lift. Four servo-driven vanes redirect the propeller's airflow to steer and oppose the body's spin. The pilot controls position and height. Allow for several iterations. Test-print the mounts and have an experienced RC builder check the propulsion and controls before committing to a full print or a parts order.

![Bridge Runner assembled with rotor crown, arches, vanes and battery](manual/assembly.png)

## 1. Prepare the printed parts

Print one each of the rotor crown, left arch and skid, right arch and skid, battery tray, electronics shelf and servo shelf. Print four control vanes and four of each column spacer. The three spacers are 32 mm (lower), 21 mm (middle) and 25 mm (upper). The skids are mirrored. Their broad, flat outer faces are already down in their STL files.

Start with blue PETG and a 0.4 mm nozzle. Use 0.2 mm layers and at least four perimeters. Start at 35–45% infill on the platforms and arches and use dense material around fastener seats. Keep ring walls and spacers fully formed. Print a vane and check the servo mount pattern before printing the rest. Confirm there are no split layers or warped mating faces. Clear holes without enlarging them beyond a usable fit. Check that M3 rods slide through 3.3 mm holes and spacers by hand. All ten meshes passed the FDM geometry check in their supplied orientation. The checker estimates small local supports at horizontal holes and bridges in the vanes and skids (about 46 mm³ per vane and 120–128 mm³ per skid). Preview those areas in the slicer. Material strength and vibration require physical checks.

![Rotor crown cutaway showing the rounded inlet, bore, tapered spoke and motor plate](manual/crown_section.png)

Install the rotor crown with the rounded inlet facing up. Inspect the lip and the four thin spoke spans for gaps between layers. The inlet has a 2.2 mm rounding radius. The cylindrical bore below the inlet is 163 mm in diameter and the guard is 33 mm tall. Keep the bore smooth and clear of cable ties or other hardware along the blade path. The four control vanes have 0.5 mm edge rounds and retain their flat horn pads.

Tools for assembly include a 2.5 mm hex key, 5.5 mm and 4 mm nut drivers or spanners, the correct small Phillips drivers, a fine saw, a file, a 2.2 mm drill, calipers, flush cutters and a small multimeter. For wiring use a temperature-controlled iron with a fine tip for the receiver and a larger tip for power wiring, electronics solder, and a heat gun. Keep the battery disconnected while fitting or soldering.

## 2. Stack the center frame and attach the skids

![Exploded view with crown, spacers, shelves and landing arches](manual/stack.png)

1. Cut four 110 mm lengths of M3 × 0.5 threaded rod. Thread a sacrificial M3 nut on before each cut, deburr the cut, then back off the nut to clear the first threads.
2. Thread one M3 locknut onto the bottom of each rod. Leave about 1 mm of thread beyond its nylon section. Pass the rods up through the battery tray with its low stop at the rear.
3. Slide on the four 32 mm spacers, then the electronics shelf, the four 21 mm spacers, then the servo shelf. Leave the center open for the servo wiring. The flight controller mounting stage below requires access to the electronics shelf, so keep the stack loose at this point.
4. Add the four 25 mm spacers and rotor crown. Fit four top locknuts. Once the electronics and wires are positioned, tighten the nuts evenly until the plates and spacers sit flat. Stop before the plastic deforms.
5. Fit the arch and skid assemblies to the outer holes of the rotor crown. The holes are at the four corners, outside the column studs. Insert four M3 × 16 screws from above and fit four M3 locknuts below. Confirm the parts sit flush and the tips of all four screws engage the nylon. Confirm the skids sit level.

## 3. Attach the four servos and vanes

![Close-up of a vane root, servo shaft and stock horn](manual/vane.png)

1. Use four Hitec HS-65HB servos. Set each servo into its mounts with its shaft pointing away from the center and its lead pointing in. The four positions are front, right, rear and left as viewed from above with the flight controller arrow pointing forward. The mounting slots allow small adjustments in tab position.
2. Dry-fit two M2 × 10 screws and two M2 locknuts per servo. Check that each screw engages through its locknut and leaves room for the rotating horn. Confirm the actual servo case and tabs sit flat and the mounts resist movement. The diagram shows a case envelope. Check screw paths against the actual horn and case.
3. With the propeller off, center each servo at its neutral signal before attaching its horn. Hold the matching stock double-arm horn flat against the printed vane pad. Keep the vane vertical at neutral and the horn center aligned with the pad's tool hole. Transfer two fastener holes using the actual arm as a template. Drill the loose printed pad on a bench. Secure the horn with two M2 × 10 screws and locknuts if the holes and clearances permit. The stock horn bore spacing and thickness require a fit test. Stop if a horn has too little material for the holes or the hardware touches the case.
4. Fit each horn using its original center screw through the access hole. Move each vane by hand with the linkage free, then with the servos powered and propeller off. Check for rubbing, binding, and loose horns. The model checks nominal deflection up to 35° each way. Set electrical endpoints inside the measured mechanical range.

## 4. Fit the power and control electronics

![Electronics shelf and battery tray showing mounting lands, relief openings and strap slots](manual/shelf_details.png)

Use the solid central area of the electronics shelf for transfer drilling. The larger side openings and the openings at the ends of the battery tray remove material. Use the long side slots for the battery straps and the recessed channels for the ESC ties.

1. Place the SpeedyBee F405 WING APP on the electronics shelf with its arrow forward, in the same direction as the front vane. Dry-fit its supplied grommets and standoffs. Use the actual lower board to mark the mount positions on the solid pads. Remove the board and drill the printed shelf only. Fit the metal standoffs with four M2 × 10 screws from below if their threaded depth allows. Check that the screw tips leave clearance inside the kit standoffs. Use the included short screws to assemble the stack. The USB connector and card slot should remain accessible through the open frame.
2. Mount the Hobbywing Skywalker 60A V2 under the battery tray. Thread two 200 × 2.5 mm ties through the small recessed channels and around the ESC body. Position its motor leads toward the rear. Keep the heat sink exposed to airflow and the top of the battery tray smooth. Verify the ESC and tie heads clear the ground when the skids touch.
3. Fit the RadioMaster RP1 V2 under the servo shelf. Insulate the board in thin shrink sleeve and secure it with a cable tie through the center opening. Support its antenna cable and keep the antenna clear of the propeller, power wires and sharp edges.
4. Fit the EMAX E3 2807 1700 KV motor to the 5 mm center plate with four included M3 × 8 screws. The model gives 3 mm nominal screw insertion. Verify the thread depth and spin the motor by hand with all screws installed. Route the wires alongside the rear diagonal spoke. Leave the propeller off.
5. Lay the 4S battery flat on the tray and use two 20 mm straps through the long side slots. Route the leads toward the rear and leave the XT60 accessible. Set the unplugged lead so it stays out of all vane paths. Do not crush or bend the pack. Check the pack's actual size and balance the assembled drone about the rotor axis before power tests. The manufacturer allows dimensional variation.

## 5. Wire with the battery unplugged

![Wiring map for the flight controller, servos, receiver, ESC, motor and battery](manual/wiring.png)

- Solder the SpeedyBee output headers. Match the servo plugs to the board markings. Signal goes to S1, S2, S3 or S4. Each red wire goes to VX. Each ground wire goes to G. Keep the servo rail at its default 4.9 V and verify it with a meter. The four servos draw up to 4.8 A in combined stall conditions. The rail is rated 4.5 A continuous and 5.5 A peak. Binding or prolonged stall is a failed setup.
- Solder RP1 V2 TX to R1, RX to T1, 5V to 5V and GND to GND at the board's four-pad UART1 group. Confirm pad labels on the exact revision. Route the antenna away from power leads and secure it at its base.
- Solder 12 AWG red and black leads to the XT60H male plug and to the power board's BAT+ pad and shared BAT/ESC negative pad. Fit the insulating shell. Solder the ESC's red input wire to ESC+ and its black input wire to the same shared negative pad. Verify polarity with continuity and voltage tests before mating the XT60. Secure the power input leads to the stack. Check clearance at the left vane through full travel with the propeller removed. The modeled gap to the negative lead narrows to about 1.2 mm, so check the actual lead and its slack in place.
- Route the ESC signal lead around the front of the battery tray and up through the right opening in the electronics shelf. Secure it to the center stack with a cable tie to keep it out of the front vane's travel. Leave slack at the plug and check the battery strap can be released without catching the lead. The CAD path is about 114 mm before service slack. Dry-fit the stock lead and plug before tying it down. Connect the throttle signal to S5 and its ground to G. Lift out and individually insulate the red 5 V pin. Keep S6 physically empty. This uses the SpeedyBee's power regulators for the board, receiver and servos.
- Fit three insulated 4 mm male bullets to the EMAX motor with solder and heat-shrink if the ESC arrives with its documented female bullets. Use the propeller-off motor check to confirm rotation. Swap any two of the three phases with power disconnected if required. Secure excess motor cable on the rear diagonal spoke and center column. Keep all cable slack below the blade and outside vane travel. The STEP shows provisional cable routes and simplified purchased-part envelopes. Test actual wire lengths, physical bends, and plug access before assembly is considered complete.

## 6. Configure the flight controller with the propeller removed

1. Use the official ArduCopter release for the **SpeedyBeeF405WING** target. The source was checked against ArduCopter 4.7.3. Follow the board's documented DFU and bootloader installation if it arrives with iNav. Install the correct bootloader before loading the .apj with the ground station. Confirm board and vehicle identity over USB. The included parameter file is for output assignment and a propeller-off bench setup.
2. Load `firmware/bridge_runner-bench.param`, write parameters, and reboot. Verify `FRAME_CLASS=8`, `SERVO1_FUNCTION`–`SERVO6_FUNCTION=33`–`38`, and `RC_SPEED=50`. S6 is mapped but unused. Keep normal servo PWM with `MOT_PWM_TYPE=0`. Verify the ESC accepts the 50 Hz signal and confirm throttle endpoint programming against its manual.
3. Bind the Pocket ELRS transmitter to the RP1 V2. Use the same supported ELRS firmware major version and compatible regulatory setting on both. Confirm UART1 protocol 23 for RC input and enable bit 13 of `RC_OPTIONS` for ELRS, preserving other required bits. Calibrate the radio and accelerometers. Assign Stabilize to a clear switch position. Set and test a deliberate motor emergency-stop switch, radio-loss response and battery monitoring. Preserve the pre-arm checks. Correct any reported setup failure before arming.
4. Verify the displayed aircraft attitude agrees with actual movement. With the propeller removed, use the ArduPilot SingleCopter direction tests. Roll right should move both front and rear vane trailing edges right. Pitch forward should move both side vane edges forward. Yaw right should move the front vane left, right vane forward, rear vane right and left vane back. Set `SERVOx_REVERSED` and endpoint parameters for the actual linkage.
5. With the propeller still removed, confirm rotation counterclockwise when viewed from above. Check that the shutdown switch stops the motor. Repeat the test while moving all servos. The flight controller should stay powered without any reset.

## 7. Stop at the bench gates

Fit the two-blade Master Airscrew RS 6 × 4.5 CCW propeller only after propeller-off tests pass. Use the stock M5 locknut. Verify the propeller seats concentrically with sufficient thread engagement and moves air downward. The side ring has 5.3 mm of nominal tip clearance in CAD. Check the actual clearance all the way around and under light hand deflection with power disconnected. The ring covers the sides of the blade path. The top and bottom are open.

Have an experienced RC builder run the assembled aircraft on a suitable restrained thrust and torque stand, behind a barrier with a remote shutoff. Check the maximum RPM with the propeller manufacturer before the powered test. Record the complete mass, battery voltage under load, current, RPM, temperature and actual upward thrust at the vane setting required to prevent spin. Establish an operating throttle limit within the propeller, motor, ESC, connector and pack limits. Start with a design target of at least 1.5× loaded weight in available thrust while retaining yaw authority. Confirm that the vanes can drive the net yaw torque in both directions around hover, with usable travel remaining in roll and pitch. Check that the controller stays powered through simultaneous vane movement and that no brownouts, vibration faults, loss of control, hot wiring, fastener motion or ring contact occur. Verify the shutdown and radio-loss behavior with the propeller removed first.

To measure efficiency, compare both revisions at the same measured thrust using the same propeller, battery condition and stand setup. Trim the vanes to cancel yaw on each frame and record steady battery voltage and current. Multiply voltage by current to get electrical watts and divide thrust in newtons by watts. Also record yaw reserve in both directions and inspect both frames for guard and spoke movement. Weigh each configuration separately to compare the power it needs to support its own weight.

Vertical lift and controllable hover still require physical validation. A bare motor thrust rating from a different propeller cannot establish either. Make any first flight a supervised short lift test only after the restrained checks pass.

## Battery charging and sourcing

The listed ToolkitRC M7AC uses a 100–240 V AC input and has XT60 and balance ports. Confirm the seller is supplying the M7AC and the correct mains plug. Connect both battery leads to the charger and select standard LiPo, 4S and 1.3 A for a 1C charge. Use the charge current and terminal voltage allowed by the pack label. Stop if the pack swells, heats unexpectedly or shows cell imbalance. Insert the two matched 18650 cells in the radio according to the marked polarity.

The parts list names the checked variants and pack sizes. Several specialty parts have overseas listings. Verify shipping to India, import charges, the charger's AC input and plug, and hazardous-goods delivery for the flight battery before ordering. One 6-inch propeller flies on the aircraft. The manufacturer's pack includes two CCW and two CW propellers. Store the others as spares and keep rotation markings visible.

## Sources

- [ArduPilot SingleCopter layout, output assignments and vane direction tests](https://ardupilot.org/copter/docs/singlecopter-and-coaxcopter.html)
- [SpeedyBee F405 WING board and I/O](https://ardupilot.org/plane/docs/common-speedybeef405wing.html)
- [ArduCopter 4.7.3 firmware archive for this board](https://firmware.ardupilot.org/Copter/stable-4.7.3/SpeedyBeeF405WING/)
- [EMAX E3 2807 specifications and included fasteners](https://shop.emaxmodel.com/products/eamx-ecoiii-series-2807-3-6s-1300kv-1500kv-1700kv-brushless-motor-drone-motor-accessories)
- [Master Airscrew RS 6 × 4.5 propeller](https://www.masterairscrew.com/products/rs-fpv-racing-6x4-5-prop-set-x4-black)
- [Hitec HS-65HB servo specification](https://hitecrcd.com/hs-65hb-mighty-karbonite-feather-servo/)
- [Hobbywing Skywalker 60A V2 documentation](https://www.hobbywingdirect.com/products/skywalker-esc-60a)
- [CNHL Black Series 4S battery specification](https://chinahobbyline.com/products/cnhl-black-series-v2-0-1300mah-14-8v-4s-130c-lipo-battery-with-xt60-plug)
- [RadioMaster Pocket Mode 2](https://radiomasterrc.com/products/pocket-radio-controller-m2) and [RadioMaster RP1 V2](https://radiomasterrc.com/products/rp1-expresslrs-2-4ghz-nano-receiver)
