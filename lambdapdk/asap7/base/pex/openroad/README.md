# ASAP7 wire resistance for OpenROAD

ASAP7 was never manufactured, so its wires have no measured resistance, and the
public sources disagree by 7.5x on M1-M3. The decks here differ only in resistance.
Capacitance and via resistance are the same in all of them.

Ohms/um at minimum width:

| PEX corner | M1-M3 | M4-M5 | M6-M7 | M8-M9 |
| --- | ---: | ---: | ---: | ---: |
| `typical` | 66.7 | 32.1 | 15.6 | 9.0 |
| `maximum` | 188 | 77 | 32 | 17.7 |
| `orfs` | 29.7-31.3 | 18.0-19.0 | 11.9-12.5 | 8.4-8.9 |

* `typical` is what the ASAP7 authors published.
* `maximum` is the copper of a real 7nm process with its wires 10% narrower and 10%
  thinner. Use it to sign off setup.
* `orfs` is the deck OpenROAD-flow-scripts ships. Use it to compare against published
  OpenROAD results on ASAP7.

## Where the numbers come from

* **`typical`:** table II of the [ASAP7 authors' 2017 paper](https://pages.hmc.edu/harris/research/asap7.pdf),
  1.2, 0.77, 0.50 and 0.36 ohms/square on M1-M3, M4-M5, M6-M7 and M8-M9, over the
  minimum widths of 18, 24, 32 and 40 nm.
* **`maximum`** starts from the copper of the industry roadmaps, at ASAP7's own pitches
  and its 2:1 aspect ratio: 130 to 133 ohms/um at 36 nm pitch and 13 to 13.3 at 80 nm in
  [ITRS 2.0 (2015)](https://www.semiconductors.org/wp-content/uploads/2018/06/5_2015-ITRS-2.0_More-Moore.pdf)
  table MM3, [IRDS 2017](https://irds.ieee.org/images/files/pdf/2017/2017IRDS_MM.pdf)
  table MM-14 and [IRDS 2020](https://irds.ieee.org/images/files/pdf/2020/2020IRDS_MM.pdf)
  table MM-13. The Fuchs-Sondheimer and Mayadas-Shatzkes model of thin copper fills in
  M4-M7: with a 2 nm barrier, grains as wide as the wire, diffuse surfaces and a grain
  boundary reflection of 0.25 it gives 133 at 36 nm pitch and 12.6 at 80 nm, so it meets
  the roadmaps at both ends. That is 133, 56, 24 and 13.3 ohms/um. The same model with
  10% less width and thickness gives `maximum`. The 10% is an assumption, foundries do
  not publish theirs.

## Other sources

| Source | M1-M3 |
| --- | ---: |
| The industry roadmaps above, at 36 nm pitch | 130-133 |
| [IMEC's copper model](https://www.epfl.ch/labs/lap/wp-content/uploads/2021/10/NikolicFeb21_GlobalIsTheNewLocalFpgaArchitectureAt5nmAndBeyond_FPGA21.pdf) fitted for 7nm (equation 1), at TSMC's 40 nm pitch | 129 |
| the same model on ASAP7's 18 nm wire, 2 to 3 nm barrier | 193-247 |
| [Extracted netlists](https://github.com/The-OpenROAD-Project/asap7sc7p5t_28/tree/main/CDL/xAct3D_extracted) of the ASAP7 cells, M1 and M2 | 233 |

The roadmaps' 130 to 133 stand for the 40 to 44 nm pitch wires of real 7nm chips. ASAP7
draws its wires narrower than that, and taken literally they would have about 200
ohms/um. `typical` is therefore about half of what real copper of ASAP7's size would
have on M1-M3.

Via resistance is from the same table II (17.2 ohms for V1-V3). Estimates for real 7nm
vias are nearer 30 ohms.

## Changing a value

Edit `_WIRE_RESISTANCE` in `lambdapdk/asap7/__init__.py` and run
`scripts/asap7_pex_rules.py`, which writes the decks from `orfs.rules`.
