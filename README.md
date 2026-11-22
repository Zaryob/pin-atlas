# Pin Atlas

Contributing a profile? Follow the [board and MCU verification workflow](docs/ADDING-BOARDS.md).

[English](README.md) · [Türkçe](README.tr.md)

[Live site](https://zaryob.github.io/pin-atlas/?lang=en) · [Verification record](docs/VERIFICATION.md) · [Pin-by-pin comparison](sources/pin-verification.csv)

A pin guide in English and Turkish, built from manufacturer documentation and identified board references. View physical pin positions, alternate functions, and wiring plans in one workspace. The interface, schematic drawings, and application code were made for this project. The console theme is shared with my personal site.

The catalog contains 112 board, header and chip profiles. It lists 7,090 physical pin records and 32,595 function assignments from 181 hash-locked source records. One further document, Nordic’s HTML-only nRF52840 DK guide, is recorded without a lock. The catalog-wide verification date is 5 November 2026. Profiles added or reviewed later carry their own verification dates.

## Pin layouts

The catalog lists each documented hardware model separately under **Development boards**, **MCU packages**, or **Common headers**, then groups models by platform/manufacturer. Type and platform filters combine with model, processor, series, and package searches. Shared geometry is reused internally; selecting NUCLEO-L432KC, for example, opens that model and its own functions rather than a generic Nucleo-32 entry. Compatibility-only aliases lead to a labeled reference, not a newly claimed MCU function map.

The underlying pin layouts include:

- **Raspberry Pi Pico family:** Pico, Pico W, Pico 2, and Pico 2 W share one 40-pin layout with 26 exposed GPIOs. Select the RP2040 function reference for Pico / Pico W, or RP2350A for Pico 2 / Pico 2 W inside that layout.
- **Raspberry Pi 40-pin GPIO:** B+, A+, Pi 2/3/4/5, Zero models, and 400/500 share one header entry. Choose common GPIO/power/ground connections or a model reference in the same view: BCM2711 alternate functions for Pi 4, RP1 for Pi 5 and Pi 500, and the BCM2835 peripheral table for Zero W, Zero 2 W and Pi 3 Model B+. This excludes older 26-pin boards and Compute Modules; some Zero headers are unpopulated and keyboard models have a rotated header.
- **NVIDIA Jetson Orin Nano:** the NVIDIA P3768 developer-kit carrier’s 40-pin J12 header, with SPI, I²C, UART, I²S, PWM and clock capabilities from the carrier specification. This is a separate pin map from Raspberry Pi; header signal names and pinmux requirements differ.
- **STM32 Blue Pill:** the STM32-base community reference with two 20-pin side headers and four SWD connections. H1/H2/SWD positions are distinct from MCU package pins; the diagram includes the MCU pin mapping and shared LED, crystal, USB and debug connections. Check clone wiring and chip markings.
- **STM32F103 packages:** separate LQFP-48 (STM32F103C8T6 / STM32F103CBT6 with 37 GPIOs), LQFP-64 (STM32F103RBT6 / STM32F103R8T6 with 51 GPIOs), and LQFP-100 (STM32F103VBT6 / STM32F103V8T6 with 80 GPIOs) views with raw MCU functions and full AFIO remap conditions from RM0008.
- **STM32 Nucleo-32 family:** F042K6 and L432KC share 30 MB1180 CN3/CN4 contacts, with separate LQFP-32 / UFQFPN-32 MCU references and I²C, VCP and oscillator bridge notes.
- **STM32 Nucleo-64 family:** ten models share one 108-contact Arduino/ST Morpho entry: NUCLEO-F103RB, F401RE, F411RE, F446RE, F303RE, L476RG, F072RB, L053R8 and L152RE (MB1136, ST UM1724 Rev 17), and NUCLEO-G474RE (MB1367, ST UM2505 Rev 7). Select the exact model to keep its MCU functions, package links and solder-bridge notes. On G474RE, D0/D1 follow the UM2505 default (USART1 on PC5/PC4).
- **STM32 Nucleo-144 family:** F767ZI, H743ZI2 and H723ZG share 240 verified physical ST Zio/Morpho positions across CN7–CN12. Model references retain their own MCU, power nets and circuit restrictions; the corrected H723 mapping preserves existing assignment IDs.
- **WeAct Black Pill v3.x:** F401CC and F411CE share one 44-contact entry, including four SWD contacts. Electrical names and positions are parsed from the manufacturer's pinned KiCad symbol and footprint; package references, USB, boot, key, LED and optional-flash notes remain explicit.
- **Nucleo-64 sources:** each model is linked to its exact STM32 package. Connector tables come from UM1724 Rev 17 (September 2025, official st.com URL) or UM2505 Rev 7 (May 2026), with package pads and selectors from pinned ST XML. CI checks the recorded UM1724/UM2505 table cells without downloading the manual PDFs.
- **STM32 package views:** STM32F401RET6, F411RET6, G474RET6, F446RET6, F303RET6, L476RGT6, F072RBT6, L053R8T6 and L152RET6 (LQFP-64), STM32H723ZGT6 (LQFP-144), plus standalone STM32F405RGT6 (LQFP-64) and STM32F407VGT6 (LQFP-100). Package pad numbers and GPIO alternate-function selectors come from ST's pinned XML sources.
- **Additional STM32 packages:** F042K6T6 (LQFP-32), L432KCU6 (UFQFPN-32), F767ZIT6 / H743ZIT6 (LQFP-144), and F401CCU6 / F411CEU6 (UFQFPN-48), linked to their exact board references. UFQFPN drawings cover the perimeter pads numbered by the source XML.
- **Arduino UNO-format headers:** UNO R3, Leonardo, UNO R4 Minima and UNO R4 WiFi share 32 main-header positions in one entry. Choose the MCU reference for the correct I²C, SPI, ADC, PWM, DAC and CAN signals. Each reference includes its six-contact main-MCU SPI/ICSP connector; BOOT replaces NC on R4.
- **Arduino Nano headers:** classic Nano, Nano Every, Nano 33 BLE Sense Rev2 and Nano ESP32 share 30 side contacts in one entry. Classic Nano adds six ICSP contacts and has analog-only A6/A7; Every has digital-capable A6/A7, different PWM support and no ICSP in this map. Nano 33 BLE Sense Rev2 (nRF52840, 22 GPIOs) and Nano ESP32 (ESP32-S3 in a u-blox NORA-W106 module, 24 GPIOs) use 3.3 V I/O and are not 5 V tolerant. On the Nano ESP32, B0, B1 and A2 are ESP32-S3 strapping pins.
- **Arduino Mega 2560 Rev3:** 92 header contacts including the end header and main MCU ICSP, 70 independent GPIOs, 16 analog inputs and 15 PWM outputs. SPI uses D50–D53.
- **Arduino Micro:** its distinct 34-contact side footprint plus six ICSP contacts. The ATmega32U4 exposes 24 independent GPIOs; SPI and 12 ADC channels follow its own core mapping.
- **Seeed Studio XIAO headers:** the 14-contact XIAO footprint is shared by XIAO RP2040 (linked to the RP2040 QFN-56 package), XIAO ESP32C3 (RISC-V, Wi-Fi/BLE) and XIAO SAMD21 (ATSAMD21G18A). The map shows how D0–D10 reach different GPIOs and peripherals on each processor. XIAO SAMD21 timer names come from the Microchip data sheet (TCC0/TCC1/TC4).
- **BBC micro:bit V2:** the 25 front edge-connector strips in physical order from the P3 end. The large rings are 0, 1, 2, 3V and GND, and the 3V and GND rings each sit between two strips. Covers nRF52833 GPIOs, touch sensing, analog inputs and shared circuits (LED matrix, A/B buttons, I²C), plus an edge-connector current-budget caution. Pin IDs of plans saved before the reorder are unchanged.
- **ESP32-DevKitC V4:** one 38-contact entry with WROOM-32E and WROVER memory references. Flash and module-specific PSRAM pins are excluded from plans; GPIO34/35/36/39 are input-only.
- **ESP32-C3-DevKitM-1:** the official MINI-1/1U 30-contact footprint with 15 exposed GPIOs, including USB and RGB LED sharing.
- **ESP32-S3-DevKitC-1 v1.1:** one 44-contact entry with WROOM-1-N8 and N8R8 references. Octal PSRAM reserves GPIO35–37; the v1.1 RGB LED uses GPIO38. Other board revisions and module memory voltages need separate verification.
- **ESP32-C6-DevKitC-1 v1.2:** 32 contacts with the ESP32-C6-WROOM-1 module and 23 GPIOs. GPIO4/5/8/9/15 are strapping pins; GPIO8 shares the RGB LED, GPIO12/13 carry USB Serial/JTAG and GPIO16/17 the USB-UART bridge.
- **Adafruit Feather RP2040:** 28 header contacts with 21 GPIOs, linked to the RP2040 QFN-56 package. The right header is ordered from the USB end as printed on Adafruit's pinout (VBAT … SDA), and pin 3 is the second 3.3 V output, not AREF.
- **PJRC Teensy 4.1:** 67 contacts: 48 edge pins, the 5-pin USB Host header, the 6-pin Ethernet header and the microSD socket pads. It has 48 GPIOs (0–47); the bottom memory pads 48–54 are not mapped. The i.MX RT1062 I/O is 3.3 V and not 5 V tolerant.
- **BeagleBone Black:** the two 46-pin P8/P9 headers (92 contacts) with 67 GPIO-capable 3.3 V contacts and 7 analog inputs (1.8 V maximum). P8.3–6 and P8.20–25 (eMMC) and P8.27–46 (HDMI) are used by on-board devices by default. P9.41/P9.42 each connect to two AM3358 balls. The board has a power-sequencing caution.
- **RP2040:** QFN-56, 30 GPIOs; the package view used by Pico/Pico W, XIAO RP2040 and Feather RP2040.
- **ATmega328P packages:** separate PDIP-28, TQFP-32, QFN/MLF-28 and QFN/MLF-32 views. Package pins and raw MCU functions are independent of Arduino numbering. Reset/clock fuses qualify the 23 GPIO-capable pins; ADC6/ADC7 exist only on 32-pin packages.
- **ATmega2560 and ATmega2561 packages:** separate TQFP-100 (ATmega2560 / ATmega1280 with 86 GPIOs) and TQFP-64 (ATmega2561 / ATmega1281 with 54 GPIOs) views with raw MCU functions; Mega board headers differ from package numbering.
- **RP2350A:** QFN-60, 30 Bank 0 GPIOs.
- **RP2350B:** QFN-80, 48 Bank 0 GPIOs.
- **Seeed Studio XIAO ESP32C6 and XIAO RP2350.** Both share the XIAO side-header footprint. The RP2350 model adds the eight rear D11–D18 pads and links to the RP2350A package.
- **Arduino Nano R4 (ABX00142).** The map includes the 5 V side headers, 3.3 V Qwiic connector and VBATT. The Nano R4 core identifies the fitted RA4M1 ports and Arduino peripheral routes.
- **LOLIN D1 mini v4.0.0 and Ai-Thinker ESP32-CAM Rev 1.6.** The D1 mini shows J2/J3, P1 and the A0 divider. ESP32-CAM shows the side headers, the camera connector and microSD contacts, with warnings for shared lines.
- **Adafruit Feather RP2350 with HSTX.** The map includes the 22-position HSTX connector and STEMMA QT. The 8 MB PSRAM variant reserves GPIO8.
- **NUCLEO-H563ZI and STM32H563ZIT6.** The MB1404-C01 map connects 240 Zio/Morpho contacts to the LQFP-144 package. The A4/A5 board setting selects the documented analog or I²C route.
- **Texas Instruments MSPM0G3507SPT.** LQFP-48 with 44 GPIOs, 314 sourced peripheral placements and TI PINCM.PF values.
- **ATmega32U4.** Leonardo connects to the TQFP-44 package documented in its schematic. Arduino Micro links to QFN-44, which uses the same perimeter numbering.
- **Renesas RA4M1 LQFP-64.** The R7FA4M1AB3CFM package links to contacts on Nano R4, UNO R4 Minima and UNO R4 WiFi.
- **Texas Instruments general-purpose MCUs.** MSPM0G3507SPM (VQFN-64), MSPM0L1306 (VQFN-32), MSPM33C321A (LQFP-64) and MSP430FR2355TPT (LQFP-48). The 40 LP-MSPM0G3507 BoosterPack contacts link to the MSPM0G3507SPM package and use the documented J14/J15 defaults.

The Pico drawing represents the common header and does not claim identical wireless, LED or internal board wiring. Processor references change alternate functions, not physical pin positions. Plans are saved per reference; old model links, exported JSON files, and saved plans remain supported. If multiple old model plans exist for the same processor, they remain individually available in Compatible boards without being merged.

Boards with a verified MCU package link support selecting a contact or package pin from either drawing. The package view also opens matching board contacts. Board drawings with multiple connectors can zoom to an individual header.

The [verification summary](public/data/verification.json) lists the dataset totals and source profiles. The central GND pad on RP2040 and RP2350 packages sits outside the perimeter pin count. The schematic drawings show pin positions and are not mechanical CAD layouts.

## Usage

**Board configuration** declares source-backed solder bridges, debug wiring, clocks and fitted components for supported STM32 references. Nucleo-32 SB16/SB18 change A5/A4 MCU routes and functions, reserve D5/D4 when coupled, and require the original analog pads to remain floating inputs. MB1364 Nucleo-144 A4/A5 presets, SB14/SB15 contacts, ST-LINK VCP and WeAct optional flash have their own constraints. Unspecified settings reserve affected contacts conservatively. Apply a configuration to update the map, connection choices and conflict checks; existing assignments remain visible even when they conflict. These declarations do not change the physical board or firmware.

**Suggest compatible pins** accepts total SPI, I²C, UART and CAN connections (for example, one SPI and two UARTs). CAN suggestions pair the TX/RX signals of one documented CAN or FDCAN instance; the bus still needs an external transceiver. Existing functions and labels are locked; complete connections count toward the requested totals. Compare up to three alternatives with bus instances, physical contacts, selectors, circuit notes and sources before adding one to the plan. SPI can require a verified hardware CS/NSS route, or leave device chip select for manual assignment. The search respects configured wiring, shared MCU pads, reserved memory and AFIO conditions. It runs in a cancellable worker and reports a reached search limit separately from an impossible request. It does not infer undocumented bus instances or electrical timing compatibility.

**Add a peripheral** in the wiring plan selects verified SPI, I²C, UART/USART or CAN signal roles from one peripheral instance. It preserves existing assignments and shows the selected pins' circuit notes and sources. Duplicate routes and incompatible STM32 AFIO remap settings are rejected; conflicting legacy browser entries remain visible with a warning.

**Print / Save PDF** creates a source-backed wiring table through the browser's print dialog. **Download SVG** includes the full top-view pin map, selected functions, labels, applied board configuration and source locators; colors and artwork are embedded for offline use.

The home page loads a roughly 56 KB catalog summary. Pin maps and their evidence load on demand with content-addressed profile files, cached navigation and a persistent retry that retains the selected model and saved plans.

Select pins, filter interfaces, search, switch to a table, mirror or rotate the diagram by 180°, add custom labels, and save a wiring plan per board. Start with an unfiltered map. Pin details prioritize matching or common functions; expand **More functions** for the rest. References are expandable, and the wiring plan has its own tab. Board headers and bare MCU packages share the same selection behavior: on smaller screens, tapping a pin opens a full-width detail sheet with a persistent save action; on desktop it updates the side panel. Closing the sheet returns focus to the selected pin or the button that opened it. Map scroll positions survive selection and filtering, including the leftmost position, while mirror/rotate/reset bring the selected pin into view. Import and export plans as JSON or share them with a link. Filters match any selected interface. The map displays the first two matching functions, and the table displays all matches.

Each pin detail links to the manufacturer document, PDF page, and table or figure supporting the physical connection and alternate functions. `F0` through `F11` are RP2350 function selectors. RP2040 uses F1–F9. Jetson names follow carrier signals, not Linux bus numbers; no F/ALT selectors are assigned to Jetson functions. `ALT0` through `ALT5` are BCM2711 selectors. ADC records describe analog inputs. The app’s `GPIO` option is a general input/output planning label and carries no manufacturer selector number.

Jetson peripheral use requires a suitable pinmux / Jetson-IO configuration and software support; saving a plan does not configure the device. NVIDIA documents 3.3 V signal levels, open-drain I²C and weak TXB0108-buffered outputs. Check the per-pin electrical notes before connecting hardware.

STM32F1 functions list the actual AFIO remap fields and allowed values from RM0008 rather than inventing AF0–AF15 selectors. Remapping applies to whole peripherals; configure all selected signals consistently and release JTAG pins when needed. The plan does not validate every joint register or board-circuit constraint.

Arduino maps use official full pinouts, connector tables and a pinned Arduino AVR core revision. They cover the listed AVR and Renesas boards; each MCU reference keeps its own capabilities and optional connector scope. Board-header contacts are distinct from Arduino digital pin numbers and MCU ports. Repeated GPIO contacts show their shared net; the plan and JSON importer reject using the same GPIO twice. USB-bridge programming headers and an exhaustive bare-MCU alternate-function map are outside this scope.

ESP GPIO matrix options describe configurable peripheral routes, not default firmware pin assignments. The selected reference retains strapping, input-only, USB/LED and flash/PSRAM restrictions. Input-only pads never offer output/PWM routes; reserved memory contacts cannot enter plans. Espressif board orientation places USB at the bottom.

**Compatible boards** opens a numbered model index with processor/reference details, the active reference and saved-plan indicators. Select a model directly; longer lists can be searched. Physical-only compatibility links open the common pinout rather than another board’s alternate-function map.

Home and library searches use the same model catalog and filters. Each model card opens its own processor reference within the shared physical layout, and the workspace heading retains the exact model name. Nucleo-32/64/144 are series labels. MCU packages remain individually selectable, and the common Raspberry Pi header is explicitly physical-only. Featured names, GPIO counts and I/O voltages come from the verified profiles. If the library cannot load, use **Try again**; saved browser plans are retained.

The site uses Umami for usage analytics. Wiring plans are stored locally in the browser.

The browser stores configured plans atomically under `pin-atlas:plans:v2`, including their hardware settings. Legacy `pin-atlas:plans:v1` entries remain as a backup; profiles without configuration retain the v1 format. Downloaded JSON files use [plan format version 3](docs/PLAN-FORMAT.md): rows identify physical contacts, signals, MCU pads and selectors, and record the profile bundle revision and source document hashes. Version 1 and 2 files remain importable, and compact share links keep using v1/v2 records. Every import goes through the same strict validation. RP2040/RP2350 PWM assignments that share a slice channel need explicit `sharedPWM` consent. Share links carry the saved plan in the URL fragment. Links and JSON imports open a preview. Saving replaces an existing plan only after you choose to replace it. Pi 4 physical pins 27 and 28 are reserved for the HAT EEPROM and excluded from regular wiring plans. Check electrical compatibility and firmware configuration against the manufacturer documentation.

## Run locally

Use Node.js with npm, Python 3, and Ruby 3.3 or newer with Bundler. Install the Jekyll dependencies before starting the local server.

```sh
git clone https://github.com/Zaryob/pin-atlas.git
cd pin-atlas
python3 scripts/jekyll.py install
npm run dev
```

Open `http://127.0.0.1:4173`. Run `npm run build` to generate `_site/` from `public/` and check the built asset paths. The repository checks require the Python packages in `requirements-source-verification.txt` (including the profile schema validator); install them in your Python environment before `npm run check`.

For browser regression checks, install the test dependencies and Chromium, then build the GitHub Pages project-path preview:

```sh
npm ci
npx playwright install chromium
npm run build:ui
npm run test:ui
```

The browser suite checks desktop and mobile dark views, model-specific search, connector zoom, keyboard navigation, loading recovery, and saved/imported/shared plans. CI runs it before deployment and checks the final compiled asset paths. Test reports and traces stay outside the published site.

Fonts are bundled locally. The interface language is chosen in this order: the `?lang=en` or `?lang=tr` URL parameter, then a language saved earlier, then the browser's first preferred language (Turkish if it starts with `tr`, English otherwise). The theme and EN/TR language preferences are shared with `zaryob.github.io`. Switching languages preserves the current board, filters, and wiring plan.

## Recheck against manufacturer documentation

```sh
python3 -m pip install -r requirements-source-verification.txt
python3 scripts/verify-official-sources.py
```

The script reads the [source manifest](sources/manifest.json), which includes manufacturer documents and source files as well as the identified Blue Pill community references. It downloads missing files to `.cache/primary-sources/`, checks the locked SHA-256 hashes, rebuilds every profile and compares the result with the checked-in files. The check fails on a changed hash or pin record. For `www.st.com` and the `www.st.com.cn` mirror, the downloader sends an HTTP/2, compressed request with a Safari-style user agent, then falls back to HTTP/1.1. In the November 2026 re-check, all seven ST PDFs downloaded this way matched their locked hashes.

GitHub Actions runs `python3 scripts/verify-official-sources.py --table-snapshots` with a cached source folder. In this mode **no ST PDF is opened**: the ST data is rebuilt from the raw table cells in `sources/extracted/`, and the manifest checks the hash of each snapshot file. A snapshot records the hash of the PDF it came from, but CI does not compare it with that PDF. The other sources are still checked by hash in this mode, and every generated pin and function is compared. Only the default command above, or `python3 scripts/record-st-tables.py`, checks the ST PDFs themselves. Two locked Espressif data sheets (ESP32-C3 v2.4 and ESP32-C6 v1.5) are no longer served at their URLs, which now return newer revisions. A run without a cached copy of those two files therefore fails until the new revisions are reviewed.

**What "verified" means.** A SHA-256 lock proves that the cited document is the one that was reviewed and has not changed. It does not prove that every value was read from it by a program. The profiles were built in three ways:

- **Parsed from the document.** The generator reads PDF tables, XML, KiCad or source files from the locked copy. This covers most STM32, Raspberry Pi, Espressif, Arduino core, Jetson, BeagleBone Black and micro:bit data.
- **Hand-recorded tables.** The generators for Adafruit Feather RP2040 and Teensy 4.1 contain tables typed in from the cited pinout and do not open the locked document. For Teensy, the PWM, ADC and port data were cross-checked against the Teensy core source, which is not a locked document.
- **Visual reading.** Some contact positions and labels were transcribed from a drawing or photo. Earlier observations are in `sources/manual-observations.json`. The recently added profiles record these readings alongside their source extractors. In [the generated verification report](public/data/verification.json), 73 of 112 profiles list visual evidence, and 700 of 7,090 pin records (9.9%) cite only visual evidence for their physical contacts.

The same record explains the IOVDD discrepancy in RP2350 Release 8. See the full method in the [verification record](docs/VERIFICATION.md).

To regenerate the dataset after reviewing the sources, run:

```sh
python3 scripts/verify-official-sources.py --write
npm run build:data
npm run check
```

`--write` regenerates `boards.json`, `evidence.json`, and `verification.json` in `public/data/` and the pin-by-pin CSV in `sources/`. When changing a document revision, review the manufacturer document and update its hash and any affected visual observations.

`npm run build:data` generates the small runtime catalog and profile/evidence bundles after validating full shared geometry. It also generates the crawlable pinout pages under `public/boards/` (English) and `public/tr/boards/` (Turkish), `public/sitemap.xml` and `public/search.json` from the same data; these are committed like `public/data/`, because the deployment job runs only Jekyll. Do not edit them by hand. `npm run check` verifies that these files match the source dataset. The separate [weekly source audit](.github/workflows/source-audit.yml) cold-downloads recorded URLs and checks their hashes, keeping external CDN availability out of the deployment path.

## Add a board

Follow [Adding a verified board or MCU](docs/ADDING-BOARDS.md). Profiles must satisfy the common JSON schema, board/package net contracts and source locks. Add the manufacturer, exact model/revision, physical connections, functions and source locations together; update the generator, runtime bundles and regression checks alongside the dataset.

Diagram renderers are `pico`, `header`, `dip`, `qfn`, `lqfp`, and `custom`. The quad renderer uses the verified `packageName` for TQFP/LQFP and expands dense 100-pin packages to keep their labels separated. A `custom` board can use a local SVG and `pins[].position` coordinates. SVG paths resolve from the app base, including deployments under `/pin-atlas/`. The coordinates mark the connection center, `side` sets the label direction, and `angle` controls optional rotation.

## GitHub Pages

Pushes to `main` trigger source verification and repository checks. After they pass, GitHub Actions builds the site with Jekyll and deploys `_site/` to GitHub Pages. See the [Pages workflow](.github/workflows/pages.yml).

## License

The application is licensed under GPL-3.0-or-later. The bundled IBM Plex Sans and IBM Plex Mono fonts are under the SIL Open Font License 1.1, and the Font Awesome Free icons under CC BY 4.0. These notices, the shared theme and the ST table cells redistributed in `sources/extracted/` are described in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Hardware verification sources are documented separately in `sources/manifest.json` and `docs/VERIFICATION.md`.

## Trademarks

Pin Atlas is an independent project. It is not affiliated with, sponsored by or endorsed by any manufacturer, foundation or community whose hardware it describes. Arduino, Raspberry Pi, STM32, Nucleo, ESP32, BBC micro:bit, BeagleBone, Teensy, Feather, XIAO, Jetson, WeAct and other product and company names are trademarks or registered trademarks of their owners and are used only to identify the hardware.
