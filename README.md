<h1 align="center">ShotFramer</h1>

<p align="center">Frames raw simulator screenshots to the exact App Store canvas sizes</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Frames raw simulator screenshots to the exact App Store canvas sizes: 6.9"  1290 x 2796 6.5"  1242 x 2688 Each input image is scaled onto a solid background canvas at the required size, so App Store Connect accepts the upload. Requires Pillow.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ShotFramer screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ShotFramer.git
cd ShotFramer
```

## Usage

```bash
python3 shot_framer.py <input_dir> [--out DIR] [--bg "#ffffff"] [--fill]
python3 shot_framer.py --about
```

## Requirements

- Pillow — `python3 -m pip install --user Pillow`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ShotFramer** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
