[![Static Badge](https://img.shields.io/badge/HACS-Custom-41BDF5?style=for-the-badge&logo=homeassistantcommunitystore&logoColor=white)](https://github.com/hacs/integration) 
![GitHub Issues or Pull Requests](https://img.shields.io/github/issues/0xQuantumHome/bayrol-home-hassistant?style=for-the-badge) 
![GitHub Release Date](https://img.shields.io/github/release-date/0xQuantumHome/bayrol-home-hassistant?style=for-the-badge&label=Latest%20Release) [![GitHub Release](https://img.shields.io/github/v/release/0xQuantumHome/bayrol-home-hassistant?style=for-the-badge)](https://github.com/0xQuantumHome/bayrol-home-hassistant/releases)
[![Downloads (total)](https://img.shields.io/github/downloads/0xQuantumHome/bayrol-home-hassistant/total?style=for-the-badge&label=Downloads%20total)](https://github.com/0xQuantumHome/bayrol-home-hassistant/releases) [![Downloads (latest)](https://img.shields.io/github/downloads/0xQuantumHome/bayrol-home-hassistant/latest/total?style=for-the-badge&label=Downloads%20latest)](https://github.com/0xQuantumHome/bayrol-home-hassistant/releases) [![GitHub Stars](https://img.shields.io/github/stars/0xQuantumHome/bayrol-home-hassistant?style=for-the-badge&logo=github&label=Stars)](https://github.com/0xQuantumHome/bayrol-home-hassistant/stargazers)


# Bayrol Pool Access Integration for Home Assistant

Monitor **and control** your Bayrol pool controller from Home Assistant: water values, dosing, salt electrolysis, filter pump, outputs and device messages. The integration connects directly to the Bayrol PoolAccess cloud via MQTT and supports the Automatic SALT, Automatic Cl-pH and Pool Manager 5 devices.

> [!TIP]
> **Enjoying the integration? Make a splash with a ⭐!**
> Every star helps other Bayrol owners discover the project and keeps the development afloat. It only takes one click on the **Star** button at the top of this page.

> [!WARNING]
> **Do not modify the integration files locally.** Since v0.9.0 HACS installs
> the integration from a release ZIP, which completely replaces the
> `custom_components/bayrol` folder on every update. Any local changes (e.g.
> manually added datapoints in `const.py`) are lost without warning. If you
> are missing a sensor or setting, please
> [open an issue](https://github.com/0xQuantumHome/bayrol-home-hassistant/issues)
> instead. Known datapoints are usually quick to add officially.

## Features

- **Live values** via MQTT: pH, redox, chlorine, salt, temperatures, electrolysis and dosing details, canister levels, flow and cover states
- **Control from Home Assistant:** pH / redox targets and alarm limits, pH and chlorine dosing, salt electrolysis, boost mode, temperature setpoints and dosing modes
- **Smart&Easy filter pump and outputs:** filtration mode with automatic detection of the pump setup (variable or fixed speed, with or without temperature sensor), pump state and speed, Out 1 to 4
- **PM5 extras:** dosing modes, outputs, heating, filter pump and balance tank (overflow pools)
- **Device messages** decoded to readable text in six languages (EN, DE, FR, ES, IT, PL), with a logbook history and a `bayrol_message` event for automations
- **Connection diagnostics:** Device Online status, last received MQTT message, WiFi and Control Module quality

  | Device | Entities |
  | --- | --- |
  | Automatic SALT | 129 |
  | Automatic Cl-pH | 106 |
  | Pool Manager 5 Chlorine | 131 |

## Tested Devices

- Bayrol Automatic Salt 5 (AS5) and Salt 7 (AS7)
- Bayrol Automatic Cl-pH
- Pool Manager 5 Chlorine
- Smart&Easy Control Module / Box (filter pump and outputs, with Automatic devices)

## Installation

### HACS (recommended)

1. Make sure you have [HACS](https://hacs.xyz/) installed
2. Search for "Bayrol" and install the integration
3. Restart Home Assistant

### Manual installation

1. Download `bayrol.zip` from the [latest release](https://github.com/0xQuantumHome/bayrol-home-hassistant/releases/latest)
2. Extract it into `custom_components/bayrol` in your Home Assistant configuration directory (the folder must contain `manifest.json` directly)
3. Restart Home Assistant

## Configuration

1. Go to Settings -> Devices & Services
2. Click "Add Integration" and search for "Bayrol"
3. Enter your **App Link Code**. You get it in the Bayrol PoolAccess web app, it looks like `A-aBcDeF`
4. Select your **device type**: Automatic SALT, Automatic Cl-pH or PM5 Chlorine. The entities you get depend on this choice

If you manage several pools, add the integration once per device. Automatic devices are named after the device name set in the Bayrol app, followed by the serial number (for example "My Pool (212ABC1-016273)"); a name you give the device in Home Assistant always takes precedence.

## Supported Entities

The **MQTT ID** is the topic suffix the device publishes under (see [MQTT Debug](#mqtt-debug)), the **Type** is the Home Assistant platform the entity is created on:

- `sensor`: read-only value
- `binary_sensor`: read-only two-state value
- `cover`: read-only pool cover state (no controls are exposed)
- `select`: writable, pick one of a fixed list of values
- `number`: writable numeric value
- `switch`: writable on/off setting
- `button`: sends a command to the device

A community reference of **all** known MQTT datapoints, including those not implemented yet, lives in [docs/DATAPOINTS.md](docs/DATAPOINTS.md). It's useful if you like to explore the topics with MQTT Explorer or want to request a new entity.

### Automatic SALT

<details>
<summary>Show all Automatic SALT entities</summary>

| MQTT ID | Name | Type | Unit |
| --- | --- | --- | --- |
| `1` | Device Online | binary_sensor | — |
| `4.2` | pH Target | number | — |
| `4.3` | pH Alert Max | number | — |
| `4.4` | pH Alert Min | number | — |
| `4.5` | pH Dosing Control Time Interval | sensor | min |
| `4.7` | pH Calibration Buffer 1 | sensor | — |
| `4.10` | Pool Volume ² | number | m³ |
| `4.26` | Redox Alert Max | number | mV |
| `4.27` | Redox Alert Min | number | mV |
| `4.28` | Redox Target | number | mV |
| `4.32` | pH Pump Capacity | sensor | L/h |
| `4.34` | Minimal Approach to Control the pH | sensor | — |
| `4.37` | Start Delay | number | min |
| `4.38` | pH Dosing Cycle | sensor | s |
| `4.47` | pH Dosing Speed | sensor | % |
| `4.51` | Polarity Reversal Times | sensor | min |
| `4.66` | Minimum Redox Production | number | % |
| `4.67` | SW Version | sensor | — |
| `4.68` | SW Date | sensor | — |
| `4.69` | Device Time | sensor | — |
| `4.77` | SE Timed Cycle Runtime | sensor | min |
| `4.82` | Redox | sensor | mV |
| `4.87` | pH Minus Manual Dosing Remaining ⁵ | sensor | min |
| `4.88` | pH Plus Manual Dosing Remaining ⁵ | sensor | min |
| `4.89` | pH Dosing Rate | sensor | % |
| `4.91` | Electrolyzer Production Rate | sensor | % |
| `4.92` | Start Delay Remaining | sensor | min |
| `4.98` | Temperature | sensor | °C |
| `4.100` | Salt | sensor | g/l |
| `4.102` | Conductivity | sensor | mS/cm |
| `4.104` | Electrolyzer Voltage | sensor | V |
| `4.105` | Electrolyzer Current | sensor | A |
| `4.107` | Battery Voltage | sensor | V |
| `4.111` | SE Production Stops In ⁵ | sensor | s |
| `4.112` | Time Before Next Polarity Reversal | sensor | s |
| `4.119` | Time Since Polarity Reversal | sensor | s |
| `4.123` | Desired Temperature | number | °C |
| `4.138` | Salt To Add | sensor | kg |
| `4.144` | Salt Preferred Level | number | g/l |
| `4.145` | Recommended Min Daily Filtration Time | sensor | h |
| `4.146` | Proposed Production Rate | sensor | % |
| `4.147` | Estimated Daily Production | sensor | mg/l |
| `4.149` | SE Timed Cycle Power | sensor | % |
| `4.150` | SE Timed Cycle Redox Limit | sensor | mV |
| `4.155` | SE Boost Progress | sensor | min |
| `4.156` | SE Timed Cycle Progress | sensor | min |
| `4.176` | Power On Time | sensor | min |
| `4.182` | pH | sensor | — |
| `4.186` | Last Power Off Duration | sensor | s |
| `4.188` | Cell Weighted Operating Time | sensor | min |
| `4.192` | pH (High Resolution) | sensor | — |
| `4.212` | Message Count | sensor | — |
| `4.239` | WiFi RSSI | sensor | dBm |
| `4.304` | Control Module Signal Strength | sensor | % |
| `4.320` | Filtration Planned Runtime Today ⁵ | sensor | s |
| `4.321` | Filtration Runtime Today ⁵ | sensor | s |
| `4.322` | Average Water Temperature | sensor | °C |
| `4.324` | SE Off-On Cycles Total | sensor | — |
| `4.325` | SE Off-On Cycles Today | sensor | — |
| `4.326` | SE Polarity Reversals Total | sensor | — |
| `4.327` | SE Polarity Reversals Today | sensor | — |
| `4.340` | pH Dosing Time Today ¹ | sensor | s |
| `4.341` | pH Daily Dosing Limit ¹ | number | L |
| `4.343` | pH Dosed Today ¹ | sensor | L |
| `5.2` | Language | sensor | — |
| `5.3` | pH Production Rate | select | — |
| `5.8` | pH Dosing Direction | sensor | — |
| `5.9` | Alarm Sound | switch | — |
| `5.17` | SE Polarity | sensor | — |
| `5.29` | Flow Pump Status | sensor | — |
| `5.35` | Cell Type | sensor | — |
| `5.37` | Gas Sensor | binary_sensor | — |
| `5.40` | Salt electrolysis ON/OFF | switch | — |
| `5.41` | Redox Mode | select | — |
| `5.42` | pH Dosing ON/OFF | switch | — |
| `5.44` | SE Current Polarity | sensor | — |
| `5.59` | pH Pause Runtime | select | — |
| `5.60` | SE Pause Runtime | select | — |
| `5.63` | SE Boost Duration | select | — |
| `5.80` | pH Minus Canister Status | sensor | — |
| `5.81` | SE Operating Mode | sensor | — |
| `5.82` | SE Polarity Status (disabled by default) | sensor | — |
| `5.83` | Cover | cover | — |
| `5.98` | Flow Contact | binary_sensor | — |
| `5.104` | SE Boost Stop | button | — |
| `5.115` | Auto Summer/Winter Time | switch | — |
| `5.118` | pH Pump Running | binary_sensor | — |
| `5.128` | pH Dosing Operating Mode | sensor | — |
| `5.147` | HW Version | sensor | — |
| `5.152` | WiFi State | sensor | — |
| `5.153` | WiFi Signal | sensor | — |
| `5.173` | Device Type | sensor | — |
| `5.174` | Web Portal State | sensor | — |
| `5.178` | Detected Device Type | sensor | — |
| `5.184` | Filtration mode ³ | select | — |
| `5.186` | Out 1 Mode | select | — |
| `5.187` | Out 2 Mode | select | — |
| `5.188` | Out 3 Mode | select | — |
| `5.189` | Out 4 Mode | select | — |
| `5.196` | Filter Pump Speed ³ | sensor | — |
| `5.197` | Filter Pump State ³ | sensor | — |
| `5.198` | Heating State ⁵ | sensor | — |
| `5.203` | Control Module Connection ⁵ | sensor | — |
| `5.239` | SW Update Required | sensor | — |
| `5.241` | Time Sync with Web | switch | — |
| `5.242` | Control Module Connection Quality | sensor | — |
| `5.275` | Flow In Status | binary_sensor | — |
| `6.2` | MAC Address | sensor | — |
| `6.3` | IP Address | sensor | — |
| `6.14` | Device Name | sensor | — |
| `6.16` | Serial Number | sensor | — |
| `6.17` | Hardware Version | sensor | — |
| `6.21` | Out 1 Name (Universal) ⁴ | sensor | — |
| `6.22` | Out 2 Name (Universal) ⁴ | sensor | — |
| `6.23` | Out 3 Name (Universal) ⁴ | sensor | — |
| `6.24` | Out 4 Name (Universal) ⁴ | sensor | — |
| `6.25` | Out 1 Name (Pool Light) ⁴ | sensor | — |
| `6.26` | Out 2 Name (Pool Light) ⁴ | sensor | — |
| `6.27` | Out 3 Name (Pool Light) ⁴ | sensor | — |
| `6.28` | Out 4 Name (Pool Light) ⁴ | sensor | — |
| `10` | Messages | sensor | — |
| `11.42` | pH Manual Dosing Active | binary_sensor | — |
| `11.43` | pH Dosing Paused | binary_sensor | — |
| `11.46` | SE Boost Active | binary_sensor | — |
| `11.47` | SE Manual Production Active | binary_sensor | — |
| `11.48` | SE Paused | binary_sensor | — |
| `13.65` | SE Boost Start | button | — |

</details>

**SE Polarity** (`5.17`) is the polarity *setting* (A, B or OFF). The polarity the cell is currently running on is reported by **SE Current Polarity** (`5.44`).
**SE Boost Start** starts the boost mode with the duration selected in **SE Boost Duration** (1 to 72 hours), **SE Boost Stop** ends it. **SE Boost Active** (`11.46`) shows whether boost is running and **SE Boost Progress** how many minutes it has been running (no value while boost is off).
The **SE Timed Cycle** sensors show the settings of the timed salt electrolysis cycle ("Zeitbegrenzter Salzelektrolyse-Zyklus" in the Bayrol web app): runtime, power, redox limit and progress.

### Automatic Cl-pH

<details>
<summary>Show all Automatic Cl-pH entities</summary>

| MQTT ID | Name | Type | Unit |
| --- | --- | --- | --- |
| `1` | Device Online | binary_sensor | — |
| `4.2` | pH Target | number | — |
| `4.3` | pH Alert Max | number | — |
| `4.4` | pH Alert Min | number | — |
| `4.5` | pH Dosing Control Time Interval | sensor | min |
| `4.7` | pH Calibration Buffer 1 | sensor | — |
| `4.10` | Pool Volume ² | number | m³ |
| `4.26` | Redox Alert Max | number | mV |
| `4.27` | Redox Alert Min | number | mV |
| `4.28` | Redox Target | number | mV |
| `4.32` | pH Pump Capacity | sensor | L/h |
| `4.33` | Cl Pump Capacity | sensor | L/h |
| `4.34` | Minimal Approach to Control the pH | sensor | — |
| `4.37` | Start Delay | number | min |
| `4.38` | pH Dosing Cycle | sensor | s |
| `4.47` | pH Dosing Speed | sensor | % |
| `4.67` | SW Version | sensor | — |
| `4.68` | SW Date | sensor | — |
| `4.69` | Device Time | sensor | — |
| `4.82` | Redox | sensor | mV |
| `4.87` | pH Minus Manual Dosing Remaining ⁵ | sensor | min |
| `4.88` | pH Plus Manual Dosing Remaining ⁵ | sensor | min |
| `4.89` | pH Dosing Rate | sensor | % |
| `4.90` | Cl Dosing Rate | sensor | % |
| `4.92` | Start Delay Remaining | sensor | min |
| `4.98` | Temperature | sensor | °C |
| `4.102` | Conductivity | sensor | mS/cm |
| `4.107` | Battery Voltage | sensor | V |
| `4.123` | Desired Temperature | number | °C |
| `4.145` | Recommended Min Daily Filtration Time | sensor | h |
| `4.176` | Power On Time | sensor | min |
| `4.182` | pH | sensor | — |
| `4.186` | Last Power Off Duration | sensor | s |
| `4.192` | pH (High Resolution) | sensor | — |
| `4.212` | Message Count | sensor | — |
| `4.239` | WiFi RSSI | sensor | dBm |
| `4.304` | Control Module Signal Strength | sensor | % |
| `4.320` | Filtration Planned Runtime Today ⁵ | sensor | s |
| `4.321` | Filtration Runtime Today ⁵ | sensor | s |
| `4.322` | Average Water Temperature | sensor | °C |
| `4.335` | Cl Dosing Time Today ¹ | sensor | s |
| `4.336` | Cl Daily Dosing Limit ¹ | number | L |
| `4.339` | Cl Dosed Today ¹ | sensor | L |
| `4.340` | pH Dosing Time Today ¹ | sensor | s |
| `4.341` | pH Daily Dosing Limit ¹ | number | L |
| `4.343` | pH Dosed Today ¹ | sensor | L |
| `5.2` | Language | sensor | — |
| `5.3` | pH Production Rate | select | — |
| `5.8` | pH Dosing Direction | sensor | — |
| `5.9` | Alarm Sound | switch | — |
| `5.28` | Flow In 230V | binary_sensor | — |
| `5.29` | Flow Pump Status | sensor | — |
| `5.37` | Gas Sensor | binary_sensor | — |
| `5.42` | pH Dosing ON/OFF | switch | — |
| `5.59` | pH Pause Runtime | select | — |
| `5.80` | pH Minus Canister Status | sensor | — |
| `5.83` | Cover | cover | — |
| `5.98` | Flow Contact | binary_sensor | — |
| `5.115` | Auto Summer/Winter Time | switch | — |
| `5.118` | pH Pump Running | binary_sensor | — |
| `5.128` | pH Dosing Operating Mode | sensor | — |
| `5.147` | HW Version | sensor | — |
| `5.152` | WiFi State | sensor | — |
| `5.153` | WiFi Signal | sensor | — |
| `5.154` | Cl Dosing ON/OFF | switch | — |
| `5.160` | Cl Pause Runtime | select | — |
| `5.165` | Cl Pump Running | binary_sensor | — |
| `5.166` | Cl Dosing Operating Mode | sensor | — |
| `5.169` | Cl Canister Status | sensor | — |
| `5.173` | Device Type | sensor | — |
| `5.174` | Web Portal State | sensor | — |
| `5.175` | Cl Adjust Dosing Amount | select | % |
| `5.178` | Detected Device Type | sensor | — |
| `5.184` | Filtration mode ³ | select | — |
| `5.186` | Out 1 Mode | select | — |
| `5.187` | Out 2 Mode | select | — |
| `5.188` | Out 3 Mode | select | — |
| `5.189` | Out 4 Mode | select | — |
| `5.196` | Filter Pump Speed ³ | sensor | — |
| `5.197` | Filter Pump State ³ | sensor | — |
| `5.198` | Heating State ⁵ | sensor | — |
| `5.203` | Control Module Connection ⁵ | sensor | — |
| `5.239` | SW Update Required | sensor | — |
| `5.241` | Time Sync with Web | switch | — |
| `5.242` | Control Module Connection Quality | sensor | — |
| `5.275` | Flow In Status | binary_sensor | — |
| `6.2` | MAC Address | sensor | — |
| `6.3` | IP Address | sensor | — |
| `6.14` | Device Name | sensor | — |
| `6.16` | Serial Number | sensor | — |
| `6.17` | Hardware Version | sensor | — |
| `6.21` | Out 1 Name (Universal) ⁴ | sensor | — |
| `6.22` | Out 2 Name (Universal) ⁴ | sensor | — |
| `6.23` | Out 3 Name (Universal) ⁴ | sensor | — |
| `6.24` | Out 4 Name (Universal) ⁴ | sensor | — |
| `6.25` | Out 1 Name (Pool Light) ⁴ | sensor | — |
| `6.26` | Out 2 Name (Pool Light) ⁴ | sensor | — |
| `6.27` | Out 3 Name (Pool Light) ⁴ | sensor | — |
| `6.28` | Out 4 Name (Pool Light) ⁴ | sensor | — |
| `10` | Messages | sensor | — |
| `11.42` | pH Manual Dosing Active | binary_sensor | — |
| `11.43` | pH Dosing Paused | binary_sensor | — |
| `11.44` | Cl Manual Dosing Active | binary_sensor | — |
| `11.45` | Cl Dosing Paused | binary_sensor | — |

</details>

### Notes for Automatic devices

¹ Daily dosing statistics require a recent PoolAccess firmware (the values were
added with app version v1.0.147); devices on older firmware never publish
these topics and the entities stay unknown. The dosing time sensors are
disabled by default and can be enabled in the entity registry. The dosed
amount is reported in steps of 0.1 L, so small daily amounts show as 0.

² Pool Volume is the writable commissioning setting the device bases its
dosing calculations on. It is disabled by default; enable it in the entity
registry only if you really need to change it from Home Assistant. The device
stores whole cubic meters.

³ See [Filtration pump (Smart&Easy)](#filtration-pump-smarteasy).

⁴ Disabled by default. Every output has one name per function: as universal output (default "Funktion 1" ...) and as pool light (default "Licht 1" ...). Enable them if you renamed your outputs in the Bayrol app.

⁵ Disabled by default, since they only matter for some setups (Smart filtration, heating or a Control Module) or show a preset while nothing is running. Enable them in the entity registry if needed.

### PM5 Chlorine

<details>
<summary>Show all PM5 Chlorine entities</summary>

| MQTT ID | Name | Type | Unit |
| --- | --- | --- | --- |
| `4.3001` | pH Target | select | — |
| `4.3002` | pH Alert Min | select | — |
| `4.3003` | pH Alert Max | select | — |
| `4.3017` | Setpoint Chlorine | select | mg/l |
| `4.3018` | Lower Alarm threshold Chlorine | select | mg/l |
| `4.3019` | Upper Alarm threshold Chlorine | select | mg/l |
| `4.3049` | Setpoint Redox | select | mV |
| `4.3051` | Redox Alert Min | select | mV |
| `4.3053` | Redox Alert Max | select | mV |
| `4.3069` | T1 Alert Min | number | °C |
| `4.3070` | T1 Alert Max | number | °C |
| `4.3074` | T2 Alert Min | number | °C |
| `4.3075` | T2 Alert Max | number | °C |
| `4.3079` | T3 Alert Min | number | °C |
| `4.3080` | T3 Alert Max | number | °C |
| `4.3118` | Heating Setpoint | number | °C |
| `4.3120` | Solar Setpoint ⁶ | number | °C |
| `4.3376` | Whirlpool Setpoint ⁶ | number | °C |
| `4.4001` | pH | sensor | — |
| `4.4008` | Cl | sensor | mg/l |
| `4.4022` | Redox | sensor | mV |
| `4.4033` | Water Temperature | sensor | °C |
| `4.4047` | Battery | sensor | V |
| `4.4069` | Air Temperature | sensor | °C |
| `4.4071` | Temperature T3 | sensor | °C |
| `4.4129` | Balance Tank Water Height ⁸ | sensor | cm |
| `4.4132` | Active Alarms | sensor | — |
| `5.5017` | pH Mode | select | — |
| `5.5018` | Cl Mode | select | — |
| `5.5020` | Redox Dosing Mode | select | — |
| `5.5213` | Heating Mode | select | — |
| `5.5427` | Filter Pump Mode | select | — |
| `5.5433` | Out 1 Mode ⁷ | select | — |
| `5.5433` | Out 1 ⁷ | button | — |
| `5.5434` | Out 2 Mode ⁷ | select | — |
| `5.5434` | Out 2 ⁷ | button | — |
| `5.5435` | Out 3 Mode ⁷ | select | — |
| `5.5435` | Out 3 ⁷ | button | — |
| `5.5436` | Out 4 Mode ⁷ | select | — |
| `5.5436` | Out 4 ⁷ | button | — |
| `5.5485` | Out 5 Mode ⁷ | select | — |
| `5.5485` | Out 5 ⁷ | button | — |
| `5.5519` | Out 6 Mode ⁷ | select | — |
| `5.5519` | Out 6 ⁷ | button | — |
| `5.5553` | Out 7 Mode ⁷ | select | — |
| `5.5553` | Out 7 ⁷ | button | — |
| `5.5587` | Out 8 Mode ⁷ | select | — |
| `5.5587` | Out 8 ⁷ | button | — |
| `5.5621` | Out 9 Mode ⁷ | select | — |
| `5.5621` | Out 9 ⁷ | button | — |
| `5.5655` | Out 10 Mode ⁷ | select | — |
| `5.5655` | Out 10 ⁷ | button | — |
| `5.6012` | pH Pump Status | sensor | — |
| `5.6013` | Cl Pump Status | sensor | — |
| `5.6015` | Redox Pump Status | sensor | — |
| `5.6028` | Out 1 Status | sensor | — |
| `5.6029` | Out 2 Status | sensor | — |
| `5.6030` | Out 3 Status | sensor | — |
| `5.6031` | Out 4 Status | sensor | — |
| `5.6039` | Heating Status | sensor | — |
| `5.6058` | Out 5 Status | sensor | — |
| `5.6059` | Out 6 Status | sensor | — |
| `5.6060` | Out 7 Status | sensor | — |
| `5.6061` | Out 8 Status | sensor | — |
| `5.6062` | Out 9 Status | sensor | — |
| `5.6063` | Out 10 Status | sensor | — |
| `5.6064` | pH Canister Level | sensor | — |
| `5.6065` | pH Status | sensor | — |
| `5.6066` | Cl Canister Level | sensor | — |
| `5.6067` | pH System Status | sensor | — |
| `5.6068` | Redox Canister Level | sensor | — |
| `5.6069` | Redox Status | sensor | — |
| `5.6071` | Cl System Status | sensor | — |
| `5.6072` | Redox System Status | sensor | — |
| `5.6083` | Filter Pump Current Speed | sensor | — |
| `5.6085` | Balance Tank Status ⁸ | sensor | — |
| `5.6086` | Balance Tank Mode ⁸ | sensor | — |
| `5.6102` | Balance Tank Available ⁸ | sensor | — |
| `5.6104` | Out 1 Available | sensor | — |
| `5.6105` | Out 2 Available | sensor | — |
| `5.6106` | Out 3 Available | sensor | — |
| `5.6107` | Out 4 Available | sensor | — |
| `5.6108` | Out 5 Available | sensor | — |
| `5.6109` | Out 6 Available | sensor | — |
| `5.6110` | Out 7 Available | sensor | — |
| `5.6111` | Out 8 Available | sensor | — |
| `5.6112` | Out 9 Available | sensor | — |
| `5.6113` | Out 10 Available | sensor | — |
| `6.10534` | Out 1 Name ⁷ | sensor | — |
| `6.10535` | Out 2 Name ⁷ | sensor | — |
| `6.10558` | Out 3 Name ⁷ | sensor | — |
| `6.10559` | Out 4 Name ⁷ | sensor | — |
| `6.10567` | Out 5 Name ⁷ | sensor | — |
| `6.10568` | Out 6 Name ⁷ | sensor | — |
| `6.10569` | Out 7 Name ⁷ | sensor | — |
| `6.10570` | Out 8 Name ⁷ | sensor | — |
| `6.10571` | Out 9 Name ⁷ | sensor | — |
| `6.10572` | Out 10 Name ⁷ | sensor | — |

</details>

⁶ **Solar Setpoint** and **Whirlpool Setpoint** are disabled by default, because not every PM5 installation has a solar or whirlpool circuit.
To use them, go to Settings -> Devices & Services -> Bayrol -> Entities, open the entity and enable it. **Heating Setpoint** is enabled by default.

⁷ Each output has an **Out x Mode** select (*On*, *Off*, *Auto*) that also shows the current mode. The older three button entities per output (for example `Out 1 On`, `Out 1 Off`, `Out 1 Auto`) are still created, but disabled by default on new installations; existing installations keep them.
The current state of an output is reported by the matching `Out x Status` sensor, and the `Out x` sensor shows its mode (On, Off, Auto). `Out x Name` (diagnostic, disabled by default) shows the name given to the output on the device (default "Universal 1" to "Universal 10"). It does not tell which function, such as backwash or the filter pump, an output is assigned to. `Out x Available` tells you whether the output can be switched manually. If it reports No, for example because the output is assigned to a function such as backwash, the device ignores manual Out commands and the select and buttons are unavailable.

⁸ The **Balance Tank** sensors are disabled by default, because only overflow pools with a balance tank control report these values. Enable them the same way as described in ⁶.
**Balance Tank Water Height** is the water level shown as "Tank: x cm" in the device web interface, **Balance Tank Mode** reports the current control mode (Ok, Refilling, Stopped, Dry Run, Dry Run Stopped, Overflow), **Balance Tank Status** the overall state (Ok, Info, Warning, Alarm) and **Balance Tank Available** whether the device has a balance tank control at all.

## Good to know

### Device messages

Automatic SALT and Automatic Cl-pH devices also expose MQTT topic `10` as a
`Messages` sensor. Its state shows the current messages as readable text in
Home Assistant's configured system language (English, German, French, Spanish,
Italian and Polish, with English as the fallback). The `message_codes`
attribute keeps the raw Bayrol codes, `message_keys` exposes the stable keys
used by the previous `bayrol-poolaccess-mqtt` bridge for automations, and
`data` provides each code, key, severity and localized message. All 43 message
codes of the current PoolAccess firmware (`8.5` to `8.47`) are decoded,
including the new daily dosing limit and out-of-range alarms.

Because the sensor only shows the *current* snapshot, every newly appearing
message is additionally recorded in two ways:

- a `bayrol_message` event is fired on the Home Assistant event bus
  (data: `code`, `key`, `type`, `message`, `device_id`), ideal for automations
  that react to specific message keys
- an `event.bayrol_<device>_message` entity records each message with its own
  timestamp, so the logbook keeps a full chronological message history

On the first payload after a restart, all currently active messages are
announced once.

#### Displaying message history

The `Messages` sensor always shows the current snapshot, so older messages
disappear from its state. If you want a persistent list of the last messages
on a dashboard, combine a small trigger-based template sensor with a Markdown
card:

<img width="500" alt="Message history card" src="https://raw.githubusercontent.com/0xQuantumHome/bayrol-home-hassistant/main/images/message-history-card.png" />

Add this to your `configuration.yaml` (or your template file):

```yaml
template:
  - trigger:
      - platform: event
        event_type: bayrol_message
    sensor:
      - name: "Pool Message History"
        unique_id: pool_message_history
        state: "{{ trigger.event.data.message }}"
        attributes:
          history: >
            {{ ([{'time': now().strftime('%b %d, %H:%M'),
                  'type': trigger.event.data.type,
                  'text': trigger.event.data.message}]
                + (this.attributes.get('history') or []))[:10] }}
```

And this Markdown card to your dashboard:

```yaml
type: markdown
title: Pool Messages
content: >
  {% set icons = {'warning': '⚠️', 'info': 'ℹ️', 'success': '✅'} %}
  {% for m in state_attr('sensor.pool_message_history', 'history') or [] %}
  {{ icons.get(m.type, '•') }} **{{ m.time }}** {{ m.text }}

  {% endfor %}
```

The sensor keeps the last 10 messages (adjust the `[:10]` slice to taste) and
survives Home Assistant restarts. Message texts follow your Home Assistant
system language.

### Filtration pump (Smart&Easy)

**Filtration mode** controls a filter pump connected to the Smart&Easy Control Module. The device has a separate filtration mode datapoint for each pump setup, the integration detects the setup from the device and writes to the matching one:

| Pump | with temperature sensor | without temperature sensor |
| --- | --- | --- |
| variable speed | `5.184` (Off, Low, Med, High, Auto, Smart, Frost) | `5.271` (Off, Low, Med, High, Auto) |
| fixed speed (on/off) | `5.256` (Off, On, Auto, Smart, Frost) | `5.272` (Off, On, Auto) |

The setup is read from the device conditions `11.74` (variable speed pump used), `11.7` / `11.71` (temperature sensor used / not used) and `11.91`-`11.94` (OUT 1-4 used as filter pump). The detected setup is shown in the attributes of the Filtration mode entity.

**Filter Pump Speed** shows the current speed of a variable speed pump. **Filter Pump State** shows whether the pump is actually running (On, Off, Blocked, Frost On, Frost Off): for a variable speed pump from `5.197`, for a fixed speed pump from the state of its OUT (`5.199`-`5.202`).

Without a Smart&Easy filter pump all three entities are unavailable.

### Connection diagnostics

**Device Online** (topic `1`) is the device status reported by the Bayrol portal (`17.<status>`). As in the official web app, only status `17.0` means offline, every other status (for example `17.2` or `17.4`) means online. The raw status is available in the `raw_value` attribute.

**Device Time** (Automatic devices, diagnostic) shows the device clock as displayed on the device (for example `2026-10-13 00:07`), combined from its date and time datapoints (`4.69`-`4.74`) and its UTC offset (`4.240`). The attribute `clock_deviation_min` shows how many minutes the device clock is ahead (+) or behind (-) of Home Assistant, `utc_offset` the offset the device uses. The device keeps UTC (synchronized via the web) and derives the offset from the local time set on the device. If timers or the daily statistics switch at unexpected times, check `clock_deviation_min`: a value other than 0 means the clock was set to a wrong time. Set the correct time on the device or in the Bayrol portal, the offset is then recalculated. **Time Sync with Web** and **Auto Summer/Winter Time** (configuration switches) correspond to the clock settings of the Bayrol app.

**Last MQTT Message** (all devices, diagnostic) shows when the integration last received a message from the device, independent of Device Online. Its `mqtt_connected` attribute shows whether the integration is connected to the Bayrol MQTT broker. The state is updated at most once per minute. A timestamp that stops advancing means no data is coming in, even if the last values in Home Assistant look current (Home Assistant does not change the "last updated" time of a sensor while its value stays the same).

### Salt electrolysis cell power

The data model contains a cell power datapoint (`4.106`), but the device never fills it: it stays at 0 W while the cell is producing, and the Bayrol app does not show it either. The integration therefore does not create a cell power entity, since it only shows values the device actually reports. If you want the power anyway, calculate it from the cell voltage and current with a [template sensor](https://www.home-assistant.io/integrations/template/):

```yaml
template:
  - sensor:
      - name: "Pool Cell Power"
        unit_of_measurement: "W"
        device_class: power
        state_class: measurement
        state: >
          {{ (states('sensor.bayrol_DEVICEID_electrolyzer_voltage') | float(0)
              * states('sensor.bayrol_DEVICEID_electrolyzer_current') | float(0)) | round(1) }}
```

Replace `DEVICEID` with your device id (see Settings → Devices & Services → Bayrol).

### Filtering stale values when the pump is off

When the filter pump is not running, water does not circulate past the probes, so pH, redox and temperature readings become physically stale. The device keeps sending the last measured values anyway, the native Bayrol app shows them the same way, and this integration deliberately mirrors that behavior. Marking those sensors as *unavailable* would also clash with Home Assistant semantics, where *unavailable* means "the data source is broken" (e.g. MQTT connection lost), not "the value is old".

If you prefer gaps in your history instead of stale readings, you can build that per sensor with a standard [template sensor](https://www.home-assistant.io/integrations/template/), using the flow status entity this integration already provides. On Automatic SALT devices this is the `Flow Contact` binary sensor (the paddle switch on the FLOW input), which is `on` while water is circulating and `off` otherwise:

```yaml
template:
  - sensor:
      - name: "Pool pH (filtered)"
        unique_id: pool_ph_filtered
        state: >
          {% if is_state('binary_sensor.bayrol_DEVICEID_flow_contact', 'on') %}
            {{ states('sensor.bayrol_DEVICEID_ph') }}
          {% else %}
            unknown
          {% endif %}
        availability: "{{ has_value('binary_sensor.bayrol_DEVICEID_flow_contact') }}"
```

Replace `DEVICEID` with your device id, the exact entity ids are listed under Settings → Devices & Services → Bayrol. On devices without a `Flow Contact` entity, use `Flow Pump Status` instead and check which states it reports (Developer Tools → States). Repeat the pattern for redox and temperature if desired.

## MQTT Debug

To debug MQTT messages from the Bayrol device, you can use [**MQTT Explorer**](https://mqtt-explorer.com). It connects to the Bayrol cloud, no access to the local network of the pool is needed.

### Step 1: Get your Access Token
First, obtain your **App Link Code** from the Bayrol PoolAccess web app.
Replace the placeholder `A-aBcDeF` in the following URL with your code and open it in your browser:

https://www.bayrol-poolaccess.de/api/?code=A-aBcDeF

You will receive a response like this:

```json
{"accessToken": "23154245abc693883ef23823","deviceSerial": "212ABC1-016273"}
```

Please note down both `accessToken` and `deviceSerial`.

### Step 2: Configure MQTT Explorer
In MQTT Explorer, enter the connection details as shown below.
Use your `accessToken` value as the **Username**.

<img width="654" height="438" alt="image" src="https://github.com/user-attachments/assets/bef549bb-e917-430b-bd07-79780a355f3d" />

### Step 3: Add Subscription
In **MQTT Explorer**, click the **ADVANCED** button and add the following subscription:

`d02/<deviceSerial>/v/#`

For example, if your `deviceSerial` is `212ABC1-016273`, the subscription will be:

`d02/212ABC1-016273/v/#`

<img width="647" height="196" alt="image" src="https://github.com/user-attachments/assets/e3b17d01-4d21-4ac4-bb28-89ad07a5804d" />

### Step 4: Connect

Click the **CONNECT** button and you should see the messages floating in:

<img width="587" height="558" alt="image" src="https://github.com/user-attachments/assets/f92df652-5848-40ab-8edb-8250b50be68d" />

## Reporting a problem

Please [open an issue](https://github.com/0xQuantumHome/bayrol-home-hassistant/issues) with your device type, the integration version and what you expected to see. Raw values help a lot. Enable debug logging in your `configuration.yaml`:

```yaml
logger:
  default: warning
  logs:
    custom_components.bayrol: debug
```

After a restart, the Home Assistant log shows every received value as `Received MQTT value: ... (topic ...)`. Please remove your device serial number and access token before posting log excerpts.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.

### Show some love ⭐

If this integration keeps your pool data flowing into Home Assistant, a star on GitHub is the easiest way to say thanks. It helps other pool owners find the project and motivates further development. 🏊
