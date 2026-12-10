# Run 2 Breadboard Motherboard

A 0.65" × 3.55" carrier that takes any Run 2 COB on its 70-pin mezzanine connector
and breaks every pin out to two 0.1" headers (2 × 35), spaced to straddle a standard
breadboard.

It reuses the routing of the [Run 1 breadboard example](../../run-1/motherboards/README.md),
turned 180° so that Run 2 COBs sit upright.

<img src="../../docs/renders/run-2/motherboards/breadboard/iso.png" width="640" alt="breadboard motherboard with a COB fitted">

## Fitting the COB

Run 2 COBs carry their pin-1 mark in the **bottom-left** corner: a plated hole with a
"1" beside it. The rocket logo is top-left.

Plug the COB in **upright**, with its "1" hole at the bottom-left. The marks around the
COB outline on the motherboard echo the COB's own marks:

- the **1** just below the bottom-left corner sits under the COB's "1" hole
- the rocket above the top-left corner matches the COB's logo
- the filled triangle above the top-right corner matches the triangle printed on the COB

<img src="../../docs/renders/run-2/motherboards/breadboard/cob-pin1.png" width="400" alt="pin-1 marking close-up">

> A COB fitted the other way round puts every signal on the wrong pin. Run 1 COBs
> had pin 1 at the top-right and do not match this board's marking.

| Top | Bottom |
| :---: | :---: |
| <img src="../../docs/renders/run-2/motherboards/breadboard/top.png" width="400" alt="top"> | <img src="../../docs/renders/run-2/motherboards/breadboard/bottom.png" width="400" alt="bottom"> |

## Pinout

Every pin is labelled on the silkscreen with its COB bond-pad number (the "pad N"
below), or **GND** / **VDD**. The labels are on **both sides** of the board, so the
pins the COB covers on top can still be read from underneath.

The header pin numbers (1–35 on each header, counted from the top, pin 1 = square pad)
appear only in this table and in the schematic.

Signal names are for the default 74-pad padring (1x1, 0p5x1, 1x0p5 COBs), where
"pad N" is bond pad N. Other COBs use the same connector pins: check that COB's
schematic for its names.

<img src="../../docs/renders/run-2/motherboards/breadboard/bottom-labels.png" width="400" alt="pad-number labels on the bottom">


| Pin | J101 (left) | J103 (right) |
| ---: | --- | --- |
| 1 | pad 46 | pad 44 |
| 2 | pad 47 | pad 43 |
| 3 | pad 48 | pad 42 |
| 4 | pad 49 | pad 41 |
| 5 | pad 50 | pad 40 |
| 6 | pad 51 | pad 39 |
| 7 | pad 52 | pad 38 |
| 8 | pad 53 | pad 37 |
| 9 | pad 54 | **VDD_IO_1** |
| 10 | pad 55 | **GND** |
| 11 | **GND** | **VDD_CORE_0** |
| 12 | **VDD_IO_2** | pad 32 |
| 13 | pad 58 | pad 31 |
| 14 | pad 59 | pad 30 |
| 15 | pad 60 | pad 29 |
| 16 | pad 61 | pad 28 |
| 17 | **PWR_AUX_1** | pad 27 |
| 18 | **GND** | **GND** |
| 19 | pad 64 | **PWR_AUX_0** |
| 20 | pad 65 | pad 24 |
| 21 | pad 66 | pad 23 |
| 22 | pad 67 | pad 22 |
| 23 | pad 68 | pad 21 |
| 24 | pad 69 | pad 20 |
| 25 | **VDD_CORE_1** | pad 19 |
| 26 | **GND** | **GND** |
| 27 | **VDD_IO_3** | **VDD_IO_0** |
| 28 | pad 0 | pad 16 |
| 29 | pad 1 | pad 15 |
| 30 | pad 2 | pad 14 |
| 31 | pad 3 | pad 13 |
| 32 | pad 4 | pad 12 |
| 33 | pad 5 | pad 11 |
| 34 | pad 6 | pad 10 |
| 35 | pad 7 | pad 9 |

The six GND pins are tied together on the COB, not on this board.

### Power pins by COB

The silk says only "VDD" because the supply on each power pin depends on the COB:

| Header pin | Silk | 1x1 / 0p5x1 / 1x0p5 | 0p5x0p5 | tqve |
| --- | --- | --- | --- | --- |
| J101-11 | GND | GND | GND | GND |
| J101-12 | VDD | VDD_IO_2 | VDD_CORE_1 | NC |
| J101-17 | VDD | PWR_AUX_1 | NC | NC |
| J101-18 | GND | GND | GND | GND |
| J101-25 | VDD | VDD_CORE_1 | VDD_IO_3 | VDD_IO_3 |
| J101-26 | GND | GND | GND | GND |
| J101-27 | VDD | VDD_IO_3 | VDD_IO_3 | VDD_IO_3 |
| J103-9 | VDD | VDD_IO_1 | VDD_IO_2 | NC |
| J103-10 | GND | GND | GND | GND |
| J103-11 | VDD | VDD_CORE_0 | VDD_IO_2 | NC |
| J103-18 | GND | GND | GND | GND |
| J103-19 | VDD | PWR_AUX_0 | VDD_IO_1 | NC |
| J103-26 | GND | GND | GND | GND |
| J103-27 | VDD | VDD_IO_0 | NC | VDD_IO_3 |

## Changes from the Run 1 breadboard example

- The whole layout is rotated 180°, so the Run 2 COB sits upright.
- The headers are renumbered so pin 1 is top-left again. **The breadboard pinout is
  therefore different from the Run 1 board.**
- New silkscreen: a COB outline with orientation marks, and every pin labelled with its
  bond-pad number or GND/VDD on both sides.
- The receptacle (J102) is no longer marked DNP. It now matches the schematic.
- The rocket logo is silkscreen only. Run 1's version had a copper rocket.

## 3D model

The receptacle footprint (J102) carries a 3D model of a Run 2 1x1 COB:
[`3d/cob_1x1-mezzanine.stpz`](3d/cob_1x1-mezzanine.stpz). It sits 3.0 mm up (the
mated stack height), so renders show the COB in place.

The receptacle's model ships in the same folder
([`3d/70P-P0.40_HC-PBB40C-70DS-0.4V-3.0-02.step`](3d/70P-P0.40_HC-PBB40C-70DS-0.4V-3.0-02.step)).
The board therefore renders complete in KiCad 10 with no extra path variables: the
headers come from KiCad's own library, everything else from `3d/`.

To rebuild the COB model after the COB changes, or to show a different COB, run
[`3d/make_cob_model.py`](3d/make_cob_model.py). That step does need
`KICAD9_3DMODEL_DIR` pointing at the `kicad_lib` repo, which holds the COB's plug
connector model.
