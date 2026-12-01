# Media audit — 1 December 2026

Status: **audited and verified for pre-render review** (Main M1 + M3, Reel R1-A, Reel R2-A).

## Cross-cycle and intra-cycle uniqueness
- Scanned **372** prior-cycle media files (`prior_media_hashes.json`): **0 hash collisions**.
- Intra-cycle uniqueness across Main, R1 and R2: **0 hash collisions** across distinct outputs (within Main, `m3-v02-fiber-tips.webm` appears briefly at 12–16 s for the M3 teaser at seek 8 s and in M3 at seek 22 s; `m1-v05` and `m1-v09` supply two non-overlapping seek ranges each inside M1).
- Visual contact sheets (`build/video/2026-12-01/previews/sheet-{m1,m3,r1,r2}.*` and fine seek checks) were visually inspected before manifest freeze.

## Selected production assets
| Output / Scenes | File | Kind | Role | Res | Dur (s) | Licence | SHA-256 (12) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Main M1:M1-01-hook (5.0s@0s) | `assets/motion/2026-12-01/main/m1-s01-cygnus-launch-nov29.jpg` | still | direct | 1618x910 | 0 | Public domain (NASA) | `785be9e67cd9` | [link](https://www.nasa.gov/news-release/nasa-science-cargo-launch-aboard-northrop-grumman-crs-25/) |
| Main M1:M1-04-capture (10.0s@0s) | `assets/motion/2026-12-01/main/m1-s02-cygnus-capture-dec01.jpg` | still | direct | 1798x1011 | 0 | Public domain (NASA) | `b65d0e737a88` | [link](https://www.nasa.gov/blogs/spacestation/2026/12/01/cygnus-xl-cargo-craft-captured-with-robotic-arm/) |
| Main M1:M1-05-unity (11.0s@0s) | `assets/motion/2026-12-01/main/m1-s03-cygnus-unity.jpg` | still | contextual | 1920x1078 | 0.04 | Public domain (NASA) | `68b0a36796e8` | [link](https://images.nasa.gov/details/iss071e439629) |
| Main M1:M1-11-planthab (11.0s@0s) | `assets/motion/2026-12-01/main/m1-s04-plant-habitat.jpg` | still | contextual | 1280x1920 | 0.04 | Public domain (NASA) | `8f6f52cdcdf3` | [link](https://images.nasa.gov/details/KSC-20161117-PH_SWW01_0024) |
| Main M1:M1-08-glovebox (11.0s@0s) | `assets/motion/2026-12-01/main/m1-s05-iss-glovebox.jpg` | still | contextual | 1920x1275 | 0.04 | Public domain (NASA) | `6d20100bd4e4` | [link](https://images.nasa.gov/details/iss023e030740) |
| Main M1:M1-02-support (7.0s@9.0s) | `assets/motion/2026-12-01/main/m1-v01-falcon9-launch.mp4` | motion | contextual | 1920x1080 | 30.633 | Public domain (NASA) | `fcef30b3bc97` | [link](https://images.nasa.gov/details/KSC-20260515-MH-SPX01-0001-SpaceX_CRS_34_Launch_SLC_40-M21111) |
| Main M1:M1-06-lab1 (12.0s@10.0s); Main M1:M1-09-lab3 (12.0s@25.0s) | `assets/motion/2026-12-01/main/m1-v05-iss-research.mp4` | motion | contextual | 1920x1080 | 67.7 | Public domain (NASA) | `ad520300b660` | [link](https://images.nasa.gov/details/jsc2025m000038-NASA_Astronaut_Jonny_Kim_Advances_Research_Aboard_Space_Station_social) |
| Main M1:M1-12-crops (12.0s@76.0s) | `assets/motion/2026-12-01/main/m1-v06-iss-crops.mp4` | motion | contextual | 1280x720 | 509.525 | Public domain (NASA) | `e16525f40c94` | [link](https://images.nasa.gov/details/KSC-20250806-MH-NAS01-0001-Veg_03J_Aboard_ISS_iss064m120041018-M15939) |
| Main M1:M1-07-lab2 (12.0s@34.0s); Main M1:M1-10-ledbio (12.0s@142.0s) | `assets/motion/2026-12-01/main/m1-v09-iss-scientist.mp4` | motion | contextual | 1280x720 | 229.483 | Public domain (NASA) | `a029e11599fa` | [link](https://images.nasa.gov/details/jsc2021m000150_Kate_Rubins_Scientist_in_Space-MP4) |
| Main M1:M1-13-microg (12.0s@150.0s) | `assets/motion/2026-12-01/main/m1-v10-don-pettit-sci.mp4` | motion | contextual | 1920x1080 | 403.648 | Public domain (NASA) | `ce7e273b9e91` | [link](https://images.nasa.gov/details/jsc2024m000154_Astronaut%20Moments%20Don%20Pettit_MP4) |
| Main M3:M3-07-ntt (11.0s@0s) | `assets/motion/2026-12-01/main/m3-s01-ntt-yoyogi-clean.png` | still | contextual | 3448x4592 | 0.0 | CC BY-SA 4.0 | `29a92f8b7125` | [link](https://commons.wikimedia.org/wiki/File:NTT_Docomo_Yoyogi_Building_5.jpg) |
| Main M3:M3-03-fiber-coil (11.0s@0s) | `assets/motion/2026-12-01/main/m3-s02-fiber-illuminated.jpg` | still | contextual | 2598x1628 | 0.04 | CC BY-SA 3.0 | `fa33da98cc8e` | [link](https://commons.wikimedia.org/wiki/File:Fiber_optic_illuminated.jpg) |
| Main M3:M3-05-patch (11.0s@0s) | `assets/motion/2026-12-01/main/m3-s03-fiber-patch.jpg` | still | contextual | 1280x960 | 0.04 | CC BY 2.0 | `dcc4a2b470c3` | [link](https://commons.wikimedia.org/wiki/File:Fiber_patch_panel_(14072890962).jpg) |
| Main M3:M3-01-tokyo (11.0s@0s) | `assets/motion/2026-12-01/main/m3-s05-tokyo-tower.jpg` | still | contextual | 5991x3370 | 0.0 | CC BY 4.0 | `3729ee522009` | [link](https://commons.wikimedia.org/wiki/File:Tokyo_Tower,_Minato_City.jpg) |
| Main M3:M3-02-shibuya (12.0s@8.0s) | `assets/motion/2026-12-01/main/m3-v01-shibuya-tokyo.webm` | motion | contextual | 1920x1080 | 58.563 | CC BY-SA 4.0 | `b002bee56f41` | [link](https://commons.wikimedia.org/wiki/File:Shibuya_Crossing,_Tokyo,_Japan_(video).webm) |
| Main M1:M1-03-teaser (4.0s@8.0s); Main M3:M3-04-fiber-tips (12.0s@22.0s) | `assets/motion/2026-12-01/main/m3-v02-fiber-tips.webm` | motion | contextual | 1280x720 | 59.518 | CC BY 3.0 | `8015ee2deb9f` | [link](https://commons.wikimedia.org/wiki/File:Fiber_Optic_Filament_Tips_(Free_to_Use_Stock_Video_Footage).webm) |
| Main M3:M3-09-night (12.0s@1.5s) | `assets/motion/2026-12-01/main/m3-v04-tokyo-tower-night.webm` | motion | contextual | 1080x1920 | 14.014 | CC BY 4.0 | `7f27af4c5a15` | [link](https://commons.wikimedia.org/wiki/File:TokyoTower-night-2019-10-29.webm) |
| Main M3:M3-06-skytree (12.0s@40.0s) | `assets/motion/2026-12-01/main/m3-v05-tokyo-skytree.webm` | motion | contextual | 1280x720 | 107.754 | CC BY 3.0 | `7e45f06fcb02` | [link](https://commons.wikimedia.org/wiki/File:Japan_-_Tokyo_Skytree_2012.webm) |
| Main M3:M3-08-storm (10.0s@0.2s) | `assets/motion/2026-12-01/main/m3-v06-tokyo-rain.webm` | motion | contextual | 1280x720 | 10.432 | CC BY 4.0 | `6b428045020d` | [link](https://commons.wikimedia.org/wiki/File:Heavy_rain_in_early_spring_in_Tokyo.webm) |
| Main M3:M3-10-bridge (14.0s@78.0s) | `assets/motion/2026-12-01/main/m3-v07-rainbow-bridge.webm` | motion | contextual | 1280x720 | 126.677 | CC BY 3.0 | `125be893e341` | [link](https://commons.wikimedia.org/wiki/File:Japan,_Tokyo_-_Rainbow_bridge_2014.webm) |
| Reel R1:R1-01-padlock (6.5s@0s) | `assets/motion/2026-12-01/r1/r1-s01-lattice-padlock.png` | still | contextual | 910x910 | 0.0 | CC BY-SA 4.0 | `d6fd3d7f752f` | [link](https://commons.wikimedia.org/wiki/File:Padlock_with_lattice_background.png) |
| Reel R1:R1-04-qsystem (6.5s@0s) | `assets/motion/2026-12-01/r1/r1-s02-quantum-system.jpg` | still | contextual | 6144x8160 | 0.0 | CC BY 4.0 | `1a9ab37feb3e` | [link](https://commons.wikimedia.org/wiki/File:IBM_Quantum_System_One.jpg) |
| Reel R1:R1-06-cryo (6.5s@0s) | `assets/motion/2026-12-01/r1/r1-s03-cryo-cables.png` | still | contextual | 5120x2880 | 0.0 | CC BY 4.0 | `c54f524d5131` | [link](https://commons.wikimedia.org/wiki/File:Cryogenic_Coaxial_Cables_and_Cryogenic_Flex_Cables_with_Dispersive_Background.png) |
| Reel R1:R1-07-rack (6.5s@0s) | `assets/motion/2026-12-01/r1/r1-s04-datacenter-rack.jpg` | still | contextual | 2860x4304 | 0.04 | CC0 | `5d4d383730b3` | [link](https://commons.wikimedia.org/wiki/File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg) |
| Reel R1:R1-02-lattice (6.5s@0s) | `assets/motion/2026-12-01/r1/r1-s05-hex-lattice.png` | still | contextual | 1116x1115 | 0.0 | CC0 | `d2d09e7d96b6` | [link](https://commons.wikimedia.org/wiki/File:16X16_hexagonal_lattice.png) |
| Reel R1:R1-03-zurich (6.0s@34.0s) | `assets/motion/2026-12-01/r1/r1-v02-ibm-zurich-pqc.webm` | motion | direct | 1920x1080 | 270.636 | CC BY 3.0 | `d4f44106d36c` | [link](https://commons.wikimedia.org/wiki/File:The_IBM_Research_Zurich_lab-_where_NIST-selected_post-quantum_cryptography_algorithms_were_developed.webm) |
| Reel R1:R1-05-qsuper (6.5s@81.5s) | `assets/motion/2026-12-01/r1/r1-v03-quantum-supercomputer.webm` | motion | contextual | 1920x1080 | 147.841 | CC BY 3.0 | `4b1b15d004f7` | [link](https://commons.wikimedia.org/wiki/File:The_100,000_Qubit_Quantum-Centric_Supercomputer_of_2033.webm) |
| Reel R2:R2-02-launch (6.5s@0s) | `assets/motion/2026-12-01/r2/r2-s01-terra-launch.jpg` | still | direct | 2339x3664 | 0.04 | Public domain | `e259b6a03115` | [link](https://commons.wikimedia.org/wiki/File:Released_to_Public_Terra_Launch_(NASA)_(446809948).jpg) |
| Reel R2:R2-04-smoke (6.7s@0s) | `assets/motion/2026-12-01/r2/r2-s02-modis-smoke.jpg` | still | direct | 4655x3409 | 0.04 | Public domain | `228b195107d0` | [link](https://commons.wikimedia.org/wiki/File:Heavy_Smoke_over_Canada_(MODIS_2025-07-14).jpg) |
| Reel R2:R2-06-florida26 (7.5s@0s) | `assets/motion/2026-12-01/r2/r2-s03-modis-florida-2026.jpg` | still | direct | 1923x1552 | 0.04 | Public domain | `a4e0984428ff` | [link](https://commons.wikimedia.org/wiki/File:Fires_in_Florida_(MODIS_2026-06-19).jpg) |
| Reel R2:R2-07-noaa20 (8.0s@0s) | `assets/motion/2026-12-01/r2/r2-s04-noaa20-viirs.jpg` | still | direct | 1920x1080 | 0.04 | Public domain | `53ee97455365` | [link](https://commons.wikimedia.org/wiki/File:First_Light_Image_from_NOAA-20_VIIRS_Captures_Thomas_Fire_(NESDIS_2017-12-14).jpg) |
| Reel R2:R2-01-bluemarble (6.5s@0s) | `assets/motion/2026-12-01/r2/r2-s05-blue-marble.jpg` | still | direct | 1919x1919 | 0.04 | Public domain (NASA) | `4dfedb2f47cb` | [link](https://images.nasa.gov/details/GSFC_20171208_Archive_e002131) |
| Reel R2:R2-05-caldor (5.0s@0s) | `assets/motion/2026-12-01/r2/r2-s06-modis-caldor.jpg` | still | direct | 1609x1218 | 0.04 | Public domain | `c7b44345b1c1` | [link](https://commons.wikimedia.org/wiki/File:Caldor_Fire_Burn_Scar_(MODIS_2021-09-02).jpg) |
| Reel R2:R2-03-worldview (4.8s@0.0s) | `assets/motion/2026-12-01/r2/r2-v01-terra-worldview.webm` | motion | direct | 1920x1080 | 4.984 | Public domain | `e229b272d689` | [link](https://commons.wikimedia.org/wiki/File:Worldview-_True_color_imagery_from_Terra_satellite_(SVS5260_-_travel_D002_stage1_Main01_WorldView_truecolor_1920x1080).webm) |

## Excluded downloaded candidates (rejected during visual audit)
- `assets/motion/2026-12-01/main/m1-v08-ng-science-promo.mp4`: excluded — prominent embedded promotional captions.
- `assets/motion/2026-12-01/main/m1-v07-iss-science-earth.mp4`: excluded — spare; 5 stills + 7 motion scenes already met with cleaner NASA clips.
- `assets/motion/2026-12-01/main/m3-s04-datacenter-racks.jpg`: excluded — circular fisheye mirror projection; replaced by Tokyo Tower night skyline (`m3-s05`).
- `assets/motion/2026-12-01/main/m3-v03-fiber-work.webm`: excluded — presenter talking head and text diagrams.
- `assets/motion/2026-12-01/r2/r2-v02-nasa-wildfires.mp4`: excluded — embedded DSCOVR/EPIC caption banner at 22.5–23.8 s flagged in pre-render review; replaced by clean NASA MODIS still `r2-s06-modis-caldor.jpg`.
- `assets/motion/2026-12-01/r2/r2-v03-modis-earthdata.mp4`: excluded — embedded caption banners; replaced by cleaner NASA Terra Worldview and NASA/NOAA PD stills.

## Planned counts vs specification (`../../PRODUCTION_SPEC.md`)
- **Main M1 (lead):** 5 stills + 7 M1 motion scenes (+ 1 M3 teaser motion clip at 12–16 s) = 131.0 s.
- **Main M3 (second):** 4 stills + 6 distinct motion clips = 116.0 s.
- **Reel R1-A:** exactly 7 segments (5 stills + 2 motion clips) = 45.0 s.
- **Reel R2-A:** exactly 7 segments (6 stills + 1 motion clip) = 45.0 s.
