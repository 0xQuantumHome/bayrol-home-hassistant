"""Constants for the Bayrol integration."""

from homeassistant.components.binary_sensor import BinarySensorDeviceClass
from homeassistant.components.cover import CoverDeviceClass
from homeassistant.components.number import NumberDeviceClass, NumberMode
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorStateClass,
)
from homeassistant.helpers.entity import EntityCategory

DOMAIN = "bayrol"

BAYROL_ACCESS_TOKEN = "bayrol_access_token"
BAYROL_DEVICE_ID = "bayrol_device_id"
BAYROL_DEVICE_TYPE = "bayrol_device_type"
BAYROL_APP_LINK_CODE = "bayrol_app_link_code"

BAYROL_HOST = "www.bayrol-poolaccess.de"
BAYROL_PORT = 8083

# Event fired on the HA bus for every newly appearing PoolAccess message
# (topic 10). Data: entry_id, device_id, code, key, type, message.
BAYROL_MESSAGE_EVENT = "bayrol_message"

# Alarm topics — these send a dict payload (no "v" key) and optionally
# require the integration to publish a quit acknowledgement.
# Payload format: {"t":"8.2002","quit_required":bool,"is_quit":bool,"active":bool,"module":str}
# Credit: discovered by @davifernan via MQTT sniffing (PR #33).
ALARM_TOPICS = {
    "8.2002": {
        "name": "Device Alarm",
        "quit_required": True,  # Device waits for s/8.2002 acknowledge
    },
    "8.2003": {
        "name": "Device Info",
        "quit_required": False,  # Informational only, no acknowledgement needed
    },
}

# MQTT value to display text mapping for Automatic models
AUTOMATIC_MQTT_TO_TEXT_MAPPING = {
    # Production rate mappings
    "19.3": "0.25x",
    "19.4": "0.5x",
    "19.5": "0.75x",
    "19.6": "1.0x",
    "19.7": "1.25x",
    "19.8": "1.5x",
    "19.9": "2x",
    "19.10": "3x",
    # 5x / 10x of the dosing amount selects (5.3, 5.175): the data model
    # uses 19.81 / 19.82 here, not 19.11 / 19.12 (e_enum_ph_dos_amount).
    "19.81": "5x",
    "19.82": "10x",
    "19.17": "Yes",
    "19.18": "No",
    "19.106": "Constant mode",
    "19.115": "Auto plus+",
    "19.195": "Auto (redox control)",
    "19.258": "filled",
    "19.259": "empty",
    # Filtration mode mappings
    "19.315": "Low",
    "19.316": "Med",
    "19.317": "High",
    "19.346": "Auto",
    "19.330": "Smart",
    "19.338": "Frost",
    "19.312": "Off",
    # Out Mode mappings
    "19.311": "Out - On",
    "19.100": "Out - Off",
    "19.345": "Out - Auto",
    # Cover state mappings
    "19.55": "OFF",
    "19.142": "Open",
    "19.143": "Closed",
}

# MQTT value to display text mapping for PM5 models
PM5_MQTT_TO_TEXT_MAPPING = {
    # Pump on/off — discovered via MQTT sniffer on PM5 Chlorine
    "7001": "Inactive",
    "7002": "Active",
    # Cl pump select options
    "7408": "On",
    "7407": "Off",
    "7427": "Auto",
    # Filter pump mode options
    "7389": "Eco",
    "7390": "Normal",
    "7391": "High",
    "7392": "Auto",
    "7393": "Off",
    # Canister / level status
    "7521": "Full",
    "7522": "Low",
    "7523": "Empty",
    # General status codes
    "7524": "Ok",
    "7525": "Info",
    "7526": "Warning",
    "7527": "Alarm",
}

# Reverse mapping for display text to MQTT values for Automatic devices
AUTOMATIC_TEXT_TO_MQTT_MAPPING = {
    v: k for k, v in AUTOMATIC_MQTT_TO_TEXT_MAPPING.items()
}

# Reverse mapping for display text to MQTT values for PM5 devices
PM5_TEXT_TO_MQTT_MAPPING = {v: k for k, v in PM5_MQTT_TO_TEXT_MAPPING.items()}


# Decode table for Automatic enum values shown by read-only sensors.
# Kept separate from AUTOMATIC_MQTT_TO_TEXT_MAPPING so the reverse
# text-to-code mapping used by select entities is not affected
# (e.g. "Yes"/"No" exist there with different codes).
# Value sets and texts extracted from the official Bayrol web app (v1.0.147).
AUTOMATIC_SENSOR_VALUE_TEXTS = {
    # Salt electrolysis operating mode (5.81)
    "19.216": "Boost",
    "19.217": "Manual",
    "19.218": "Off",
    "19.219": "Paused",
    "19.220": "Cell protection, stopped",
    "19.221": "Cell protection",
    "19.222": "Constant",
    "19.223": "Safe mode",
    "19.224": "Auto",
    "19.225": "Auto Plus",
    "19.226": "Test cycle",
    "19.227": "Blocked",
    "19.228": "No cell",
    "19.306": "Temperature low",
    # Dosing operating mode (5.128 pH, 5.166 chlorine)
    "19.232": "Auto",
    "19.233": "Pump test",
    "19.234": "Manual",
    "19.235": "Blocked",
    "19.236": "Off",
    "19.237": "Paused",
    # Heating state (5.198); 19.55 decodes as "OFF" in sensor.py
    "19.54": "ON",
    "19.347": "Blocked",
    "19.348": "Frost OFF",
    "19.349": "Frost ON",
    # Connected cell type (5.35)
    "19.97": "No cell",
    "19.98": "5 plates",
    "19.99": "7 plates",
    "19.178": "Final production test",
    # Control Module connection status (5.203)
    "19.318": "Not connected",
    "19.319": "Connected",
    "19.320": "Connection lost",
    # HW version (5.147)
    "19.261": "1.0.0.0",
    "19.262": "1.1.0.0",
    # WiFi state (5.152)
    "19.263": "WiFi switched off",
    "19.264": "No WiFi network selected",
    "19.265": "Initializing WiFi",
    "19.266": "No reply from WiFi module",
    "19.267": "Connecting WiFi",
    "19.290": "WiFi or password error",
    "19.291": "Connecting internet",
    "19.292": "WiFi connected / no internet connection",
    "19.293": "Initializing DNS",
    "19.294": "DNS error",
    "19.309": "Connected",
    # WiFi signal (5.153)
    "19.268": "Full",
    "19.269": "Medium",
    "19.270": "Weak",
    # Device type (5.173 / 5.178)
    "19.274": "Automatic SALT",
    "19.275": "Automatic Cl-pH (T)",
    "19.276": "Automatic Cl-pH",
    "19.277": "Automatic pH",
    "19.289": "Auto detect failed",
    # Web portal state (5.174)
    "19.281": "Not connected",
    "19.282": "Waiting for WiFi connection",
    "19.283": "Please enter Web portal PIN",
    "19.284": "Connecting Web portal",
    "19.285": "No reply from Web portal",
    "19.286": "Device registration",
    "19.295": "No connection | PIN? | Registration?",
    "19.296": "Registration successful",
    "19.297": "Initializing MQTT",
    "19.298": "MQTT configuration failed",
    "19.299": "Connecting MQTT",
    "19.300": "MQTT connection failed",
    "19.301": "MQTT connected",
    "19.307": "Sending data",
    "19.308": "Retry sending data",
    "19.310": "Connected",
    # SW update required (5.239)
    "19.336": "Yes",
    "19.337": "No",
    # Control Module connection quality (5.242)
    "19.331": "No connection",
    "19.332": "Unstable",
    "19.333": "Good",
    "19.334": "Optimal",
    # Language (5.2)
    "19.19": "Deutsch",
    "19.20": "English",
    "19.21": "Francais",
    "19.22": "Espanol",
    "19.23": "Italiano",
    "19.25": "Polski",
    # Flow pump status (5.29), variable-speed states; 19.95/19.96 decode
    # via the existing match cases
    "19.350": "Filtration low",
    "19.351": "Filtration medium",
    "19.352": "Filtration high",
    "19.353": "Filtration off / Flow on",
    # pH dosing direction (5.8)
    "19.38": "pH-Minus (acid)",
    "19.39": "pH-Plus (base)",
    # Salt electrolysis polarity (5.17); 19.55 "OFF" decodes via match case
    "19.89": "A",
    "19.90": "B",
    # Pause runtime (5.59 / 5.60)
    "19.123": "1 hour",
    "19.124": "2 hours",
    "19.125": "4 hours",
    "19.126": "8 hours",
    "19.127": "12 hours",
    "19.128": "24 hours",
    "19.129": "48 hours",
}

# Value set of the pause duration selects (5.59, 5.60, 5.160)
PAUSE_RUNTIME_TEXTS = {
    "19.123": "1 hour",
    "19.124": "2 hours",
    "19.125": "4 hours",
    "19.126": "8 hours",
    "19.127": "12 hours",
    "19.128": "24 hours",
    "19.129": "48 hours",
}

# Common sensor types for Automatic devices
SENSOR_TYPES_AUTOMATIC = {
    # Device status as seen by the Bayrol portal (17.<status>). Like the
    # official web app (DeviceDriver.js), only status 0 means offline and
    # every other status online; devices report e.g. 17.2 or 17.4 while
    # online (#51, #55).
    "1": {
        "name": "Device Online",
        "device_class": BinarySensorDeviceClass.CONNECTIVITY,
        "entity_type": "binary_sensor",
        "off_values": ("17.0",),
        "on_prefix": "17.",
    },
    # Dosing/production mode states (0/1). Verified dynamic on AS5 in #51.
    "11.42": {
        "name": "pH Manual Dosing Active",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    "11.43": {
        "name": "pH Dosing Paused",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    # pH dosing direction (read-only): acid or base. Shown when a
    # temperature sensor is present. Verified on AS5 and Cl-pH in #51.
    "5.8": {
        "name": "pH Dosing Direction",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Writable desired temperature (heating setpoint), shown when a
    # temperature sensor is present. 4.0-40.0 C. Verified in #51.
    "4.123": {
        "name": "Desired Temperature",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 4.0,
        "max": 40.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    # Device identity and network diagnostics (string topics). Not
    # broadcast proactively, but the device answers the g/ poll the
    # integration sends on subscribe (confirmed on AS5 in #51).
    "6.2": {
        "name": "MAC Address",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    "6.3": {
        "name": "IP Address",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    "6.16": {
        "name": "Serial Number",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    "6.17": {
        "name": "Hardware Version",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    # Device name as set in the Bayrol app (e_string_device_name). Also
    # used for the device name in Home Assistant ("<name> (<serial>)"),
    # unless the user renamed the device there.
    "6.14": {
        "name": "Device Name",
        "device_name": True,
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    # User-defined output names, one set per output function: as universal
    # output (default "Funktion 1" ...) and as pool light (default
    # "Licht 1" ...). Disabled by default, since the defaults add little.
    "6.21": {
        "name": "Out 1 Name (Universal)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.22": {
        "name": "Out 2 Name (Universal)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.23": {
        "name": "Out 3 Name (Universal)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.24": {
        "name": "Out 4 Name (Universal)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.25": {
        "name": "Out 1 Name (Pool Light)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.26": {
        "name": "Out 2 Name (Pool Light)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.27": {
        "name": "Out 3 Name (Pool Light)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.28": {
        "name": "Out 4 Name (Pool Light)",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "4.2": {
        "name": "pH Target",
        "device_class": NumberDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": None,
        "entity_type": "number",
        "min": 6.2,
        "max": 8.2,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "4.3": {
        "name": "pH Alert Max",
        "device_class": NumberDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": None,
        "entity_type": "number",
        "min": 7.2,
        "max": 8.7,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "4.4": {
        "name": "pH Alert Min",
        "device_class": NumberDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": None,
        "entity_type": "number",
        "min": 5.7,
        "max": 7.2,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "4.5": {
        "name": "pH Dosing Control Time Interval",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    # pH value of calibration buffer 1 (e_num_cal_ph_buffer_1, one decimal,
    # range 5.0-9.0); was mislabeled as a minute counter before 0.9.7.
    "4.7": {
        "name": "pH Calibration Buffer 1",
        "device_class": SensorDeviceClass.PH,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.26": {
        "name": "Redox Alert Max",
        "device_class": NumberDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "number",
        "min": 500,
        "max": 995,
        "step": 5,
        "mode": NumberMode.BOX,
    },
    "4.27": {
        "name": "Redox Alert Min",
        "device_class": NumberDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "number",
        "min": 200,
        "max": 850,
        "step": 5,
        "mode": NumberMode.BOX,
    },
    "4.28": {
        "name": "Redox Target",
        "device_class": NumberDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "number",
        "min": 400,
        "max": 950,
        "step": 5,
        "mode": NumberMode.BOX,
    },
    "4.34": {
        "name": "Minimal Approach to Control the pH",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.37": {
        "name": "Start Delay",
        "device_class": None,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "number",
        "min": 1,
        "max": 60,
        "step": 1,
        "mode": NumberMode.BOX,
    },
    "4.38": {
        "name": "pH Dosing Cycle",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
    },
    "4.47": {
        "name": "pH Dosing Speed",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    "4.67": {
        "name": "SW Version",
        "device_class": None,
        "state_class": None,  # Firmware version is not a measurement
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.68": {
        "name": "SW Date",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,  # Treat result as string
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Device clock, combined from its date and time datapoints
    # (e_num_time_h/_min, e_num_date_d/_m/_y, e_num_rtc_utc_offset_in_s).
    # Device local time = UTC + utc_offset; the device derives the offset
    # from the local time set by the user. Seconds (4.71) are not
    # published, the minute is pushed once per minute. Keeps the unique_id
    # of the former 4.69 sensor ("Hourly Counter").
    "4.69": {
        "name": "Device Time",
        "entity_type": "sensor",
        "device_time": True,
        "entity_category": EntityCategory.DIAGNOSTIC,
        "time_topics": {
            "hour": "4.69",
            "minute": "4.70",
            "day": "4.72",
            "month": "4.73",
            "year": "4.74",
            "utc_offset": "4.240",
        },
    },
    "4.82": {
        "name": "Redox",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "sensor",
    },
    "4.89": {
        "name": "pH Dosing Rate",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    # Daily dosing statistics, added with PoolAccess firmware v1.0.147.
    # Devices on older firmware never publish these topics.
    "4.343": {
        "name": "pH Dosed Today",
        "device_class": SensorDeviceClass.VOLUME,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 10,
        "unit_of_measurement": "L",
        "entity_type": "sensor",
    },
    # Writable daily dosing limit behind the al_ph_dos_limit alarm
    # (e_num_ph_max_daily_dos_in_l_dec1, device default 4.0 l).
    "4.341": {
        "name": "pH Daily Dosing Limit",
        "device_class": NumberDeviceClass.VOLUME,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "L",
        "entity_type": "number",
        "min": 0.1,
        "max": 50.0,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "4.340": {
        "name": "pH Dosing Time Today",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "4.98": {
        "name": "Temperature",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "sensor",
    },
    "4.102": {
        "name": "Conductivity",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "mS/cm",
        "entity_type": "sensor",
    },
    "4.107": {
        "name": "Battery Voltage",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "V",
        "entity_type": "sensor",
    },
    # Writable commissioning setting. Bayrol warns that many functions
    # adjust to the pool volume, therefore disabled by default.
    "4.10": {
        "name": "Pool Volume",
        "device_class": NumberDeviceClass.VOLUME,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "m³",
        "entity_type": "number",
        "min": 1.0,
        "max": 500.0,
        "step": 1.0,
        "mode": NumberMode.BOX,
        "enabled_default": False,
    },
    "4.92": {
        "name": "Start Delay Remaining",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    "4.145": {
        "name": "Recommended Min Daily Filtration Time",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "h",
        "entity_type": "sensor",
    },
    "4.176": {
        "name": "Power On Time",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    "4.212": {
        "name": "Message Count",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.239": {
        "name": "WiFi RSSI",
        "device_class": SensorDeviceClass.SIGNAL_STRENGTH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "dBm",
        "entity_type": "sensor",
    },
    "4.304": {
        "name": "Control Module Signal Strength",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    "5.2": {
        "name": "Language",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Acoustic alarm signal in case of messages (e_enum_alarm_sound), a
    # writable setting: 19.17 Yes / 19.18 No (default). Was a read-only
    # sensor before 0.9.7.
    "5.9": {
        "name": "Alarm Sound",
        "entity_type": "switch",
        "on_value": "19.17",
        "off_value": "19.18",
        "icon": "mdi:volume-high",
    },
    # Statistics and operating states (data model cross-check, 0.9.7)
    "4.192": {
        "name": "pH (High Resolution)",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.322": {
        "name": "Average Water Temperature",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "sensor",
    },
    # Smart filtration runtime of today, only with a variable speed pump in
    # Smart mode (seconds).
    "4.320": {
        "name": "Filtration Planned Runtime Today",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "4.321": {
        "name": "Filtration Runtime Today",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "4.186": {
        "name": "Last Power Off Duration",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    # Remaining time of a manual dosing run; shows the configured duration
    # while no manual dosing is running.
    "4.87": {
        "name": "pH Minus Manual Dosing Remaining",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "4.88": {
        "name": "pH Plus Manual Dosing Remaining",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "5.128": {
        "name": "pH Dosing Operating Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.118": {
        "name": "pH Pump Running",
        "device_class": BinarySensorDeviceClass.RUNNING,
        "entity_type": "binary_sensor",
        "on_values": ("19.17",),
        "off_values": ("19.18",),
    },
    # Heating via the Smart&Easy module: On, Off, Blocked, Frost On/Off.
    "5.198": {
        "name": "Heating State",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "5.203": {
        "name": "Control Module Connection",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    # Calibrated dosing capacity of the pH pump in l/h (one decimal). The
    # device has separate values for the standard and the 6 l pump; 11.70
    # (e_c_pump_6l) tells which one is installed (#46). Read-only on
    # purpose: a wrong value would falsify the dosing calculation.
    "4.32": {
        "name": "pH Pump Capacity",
        "entity_type": "sensor",
        "pump_capacity": {"standard": "4.32", "pump_6l": "4.217", "condition": "11.70"},
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    # Clock settings, as switches like in the Bayrol app. The device keeps
    # UTC (synchronized via the web when 5.241 is on) and derives the UTC
    # offset from the local time set on the device.
    # Synchronize time with web (e_enum_ntp_sync_on_off): 19.54 On / 19.55 Off.
    "5.241": {
        "name": "Time Sync with Web",
        "entity_type": "switch",
        "on_value": "19.54",
        "off_value": "19.55",
        "icon": "mdi:web-clock",
        "entity_category": EntityCategory.CONFIG,
    },
    # Automatic summer/winter time changeover
    # (e_enum_auto_summer_winter_time): 19.17 Yes / 19.18 No.
    "5.115": {
        "name": "Auto Summer/Winter Time",
        "entity_type": "switch",
        "on_value": "19.17",
        "off_value": "19.18",
        "icon": "mdi:sun-clock",
        "entity_category": EntityCategory.CONFIG,
    },
    # Pause durations (e_enum_*_pause_runtime): the duration used when
    # dosing / production is paused. Writable settings; selects since 0.9.7
    # (read-only sensors before).
    "5.59": {
        "name": "pH Pause Runtime",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.123",  # 1 hour
            "19.124",  # 2 hours
            "19.125",  # 4 hours
            "19.126",  # 8 hours
            "19.127",  # 12 hours
            "19.128",  # 24 hours
            "19.129",  # 48 hours
        ],
        "mqtt_values": PAUSE_RUNTIME_TEXTS,
    },
    "5.147": {
        "name": "HW Version",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.152": {
        "name": "WiFi State",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.153": {
        "name": "WiFi Signal",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.173": {
        "name": "Device Type",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.174": {
        "name": "Web Portal State",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.178": {
        "name": "Detected Device Type",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.239": {
        "name": "SW Update Required",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.242": {
        "name": "Control Module Connection Quality",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.182": {
        "name": "pH",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.3": {
        "name": "pH Production Rate",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.3",  # 0.25x
            "19.4",  # 0.5x
            "19.5",  # 0.75x
            "19.6",  # 1.0x
            "19.7",  # 1.25x
            "19.8",  # 1.5x
            "19.9",  # 2x
            "19.10",  # 3x
            "19.81",  # 5x
            "19.82",  # 10x
        ],
    },
    "5.42": {
        "name": "pH Dosing ON/OFF",
        "entity_type": "switch",
        "on_value": "19.17",
        "off_value": "19.18",
        "icon": "mdi:beaker",
    },
    # BNC paddle switch contact. Same availability condition as 5.29 in the
    # device model, so it exists on Cl-pH as well (verified need in #51).
    "5.98": {
        "name": "Flow Contact",
        "device_class": BinarySensorDeviceClass.RUNNING,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "binary_sensor",
        "on_values": ("19.177",),  # Contact closed: water is flowing
        "off_values": ("19.176",),  # Contact open: no water flow
    },
    # State of the 230V flow input. Stays "off" on installations using
    # the BNC paddle switch (those report through 5.29/5.98), verified on
    # AS5 and Cl-pH in #51.
    "5.275": {
        "name": "Flow In Status",
        "device_class": BinarySensorDeviceClass.RUNNING,
        "entity_type": "binary_sensor",
        "on_values": ("19.355",),  # Flow in ON
        "off_values": ("19.354",),  # Flow in OFF
    },
    "5.29": {
        "name": "Flow Pump Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.37": {
        "name": "Gas Sensor",
        "device_class": BinarySensorDeviceClass.GAS,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "binary_sensor",
        "on_values": ("19.104",),  # Gas detected
        "off_values": ("19.105",),  # Water detected
    },
    "5.80": {
        "name": "pH Minus Canister Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.83": {
        "name": "Cover",
        "device_class": CoverDeviceClass.SHUTTER,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "cover",
        "open_values": ("19.142",),
        "closed_values": ("19.143",),
        "unknown_values": ("19.55",),  # Cover status is disabled
    },
    # Filtration pump connected to the Smart&Easy module (#54). One select
    # for four mode datapoints: which one applies depends on the pump type
    # and on whether a temperature sensor is used. The device reports both
    # as conditions (topic type 11), the same ones the official web app uses
    # to choose its menus. Resolution logic: pump.py. The key keeps the
    # unique_id of the former 5.184 select.
    "5.184": {
        "name": "Filtration mode",
        "entity_type": "select",
        "filtration": True,
        "conditions": {
            "vsp_used": "11.74",
            "temp_used": "11.7",
            "temp_not_used": "11.71",
            # Which OUT a fixed speed (on/off) pump is wired to
            "out_filter_pump": {"11.91": 1, "11.92": 2, "11.93": 3, "11.94": 4},
        },
        "mode_topics": {
            "vsp_temp": "5.184",
            "vsp_no_temp": "5.271",
            "fixed_temp": "5.256",
            "fixed_no_temp": "5.272",
        },
        "mode_options": {
            "5.184": {
                "19.315": "Low",
                "19.316": "Med",
                "19.317": "High",
                "19.346": "Auto",
                "19.330": "Smart",
                "19.338": "Frost",
                "19.312": "Off",
            },
            "5.271": {
                "19.315": "Low",
                "19.316": "Med",
                "19.317": "High",
                "19.346": "Auto",
                "19.312": "Off",
            },
            "5.256": {
                "19.313": "On",
                "19.346": "Auto",
                "19.330": "Smart",
                "19.338": "Frost",
                "19.312": "Off",
            },
            "5.272": {
                "19.313": "On",
                "19.346": "Auto",
                "19.312": "Off",
            },
        },
    },
    # Actual filter pump state. Speed only exists for a variable speed pump;
    # the on/off state comes from 5.197 for a variable speed pump and from
    # the state of its OUT for a fixed speed pump (#54).
    "5.196": {
        "name": "Filter Pump Speed",
        "entity_type": "sensor",
        "pump_sensor": "speed",
        "value_texts": {
            "19.312": "Off",
            "19.315": "Low",
            "19.316": "Med",
            "19.317": "High",
        },
    },
    "5.197": {
        "name": "Filter Pump State",
        "entity_type": "sensor",
        "pump_sensor": "state",
        "out_state_topics": {1: "5.199", 2: "5.200", 3: "5.201", 4: "5.202"},
        "value_texts": {
            "19.54": "On",
            "19.55": "Off",
            "19.347": "Blocked",
            "19.348": "Frost Off",
            "19.349": "Frost On",
        },
    },
    "5.186": {
        "name": "Out 1 Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.311",  # Out On
            "19.100",  # Out Off
            "19.345",  # Out Auto
        ],
    },
    "5.187": {
        "name": "Out 2 Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.311",  # Out On
            "19.100",  # Out Off
            "19.345",  # Out Auto
        ],
    },
    "5.188": {
        "name": "Out 3 Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.311",  # Out On
            "19.100",  # Out Off
            "19.345",  # Out Auto
        ],
    },
    "5.189": {
        "name": "Out 4 Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.311",  # Out On
            "19.100",  # Out Off
            "19.345",  # Out Auto
        ],
    },
}

# Additional sensor types for Automatic SALT
SENSOR_TYPES_AUTOMATIC_SALT = {
    **SENSOR_TYPES_AUTOMATIC,  # Include all base sensors
    # Salt electrolysis statistics and states (0.9.7)
    "4.324": {
        "name": "SE Off-On Cycles Total",
        "device_class": None,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.325": {
        "name": "SE Off-On Cycles Today",
        "device_class": None,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.326": {
        "name": "SE Polarity Reversals Total",
        "device_class": None,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.327": {
        "name": "SE Polarity Reversals Today",
        "device_class": None,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Operating time weighted by production power (minutes x %), an
    # indicator of cell wear.
    "4.188": {
        "name": "Cell Weighted Operating Time",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    "4.111": {
        "name": "SE Production Stops In",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "5.81": {
        "name": "SE Operating Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.35": {
        "name": "Cell Type",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    "11.46": {
        "name": "SE Boost Active",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    "11.47": {
        "name": "SE Manual Production Active",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    "11.48": {
        "name": "SE Paused",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    # 4.106 (e_num_var_se_power, cell power) is not created: the device
    # never fills it (stays 0 while the cell produces, verified on a live
    # Automatic SALT) and the Bayrol web app does not show it (#57).
    "4.138": {
        "name": "Salt To Add",
        "device_class": SensorDeviceClass.WEIGHT,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "kg",
        "entity_type": "sensor",
    },
    "4.146": {
        "name": "Proposed Production Rate",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    "4.147": {
        "name": "Estimated Daily Production",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "mg/l",
        "entity_type": "sensor",
    },
    # Polarity setting (e_enum_se_polarity): A, B or OFF. OFF does not mean
    # the cell is off, the active polarity is reported by 5.44 (#54).
    "5.17": {
        "name": "SE Polarity",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.44": {
        "name": "SE Current Polarity",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Value set not documented in the web app; shown raw until confirmed.
    "5.82": {
        "name": "SE Polarity Status",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "enabled_default": False,
    },
    # Boost start is a device function (topic type 13), called with value 1
    # exactly like the web app (DeviceDriver.js I_CallFunction). It uses the
    # boost duration stored on the device (SE Boost Duration, #54).
    "13.65": {
        "name": "SE Boost",
        "entity_type": "button",
        "actions": {"Start": 1},
    },
    # Boost is stopped by setting "Activate BOOST mode" (5.104) to No. It
    # switches to Yes (19.17) together with SE Boost Active while boost
    # runs; setting No (19.18) stopped boost on a live Automatic SALT (#54).
    # The device function 13.46 (e_func_se_boost_exit) did not stop it.
    "5.104": {
        "name": "SE Boost",
        "entity_type": "button",
        "actions": {"Stop": "19.18"},
        # Keeps the unique_id of the beta.2-4 button (13.46) so existing
        # entity IDs and automations stay valid.
        "unique_id_topic": "13.46",
    },
    # Boost duration (e_enum_se_boost_runtime). Value set from the web app
    # data model (Enums.js, 6 values); 19.123 = 1 hour confirmed on a live
    # Automatic SALT (#54).
    "5.63": {
        "name": "SE Boost Duration",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.123",  # 1 hour
            "19.125",  # 4 hours
            "19.127",  # 12 hours
            "19.128",  # 24 hours
            "19.129",  # 48 hours
            "19.130",  # 72 hours
        ],
        "mqtt_values": {
            "19.123": "1 hour",
            "19.125": "4 hours",
            "19.127": "12 hours",
            "19.128": "24 hours",
            "19.129": "48 hours",
            "19.130": "72 hours",
        },
    },
    # Minutes since boost started. The device reports -1 while boost is not
    # running (default value in the data model), shown as no value.
    "4.155": {
        "name": "SE Boost Progress",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
        "negative_as_none": True,
    },
    # Timed salt electrolysis cycle ("Zeitbegrenzter Salzelektrolyse-Zyklus"
    # in the web app), read-only for now (#54).
    "4.77": {
        "name": "SE Timed Cycle Runtime",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    "4.149": {
        "name": "SE Timed Cycle Power",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    "4.150": {
        "name": "SE Timed Cycle Redox Limit",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "sensor",
    },
    "4.156": {
        "name": "SE Timed Cycle Progress",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
        "negative_as_none": True,
    },
    "5.60": {
        "name": "SE Pause Runtime",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.123",  # 1 hour
            "19.124",  # 2 hours
            "19.125",  # 4 hours
            "19.126",  # 8 hours
            "19.127",  # 12 hours
            "19.128",  # 24 hours
            "19.129",  # 48 hours
        ],
        "mqtt_values": PAUSE_RUNTIME_TEXTS,
    },
    "4.51": {
        "name": "Polarity Reversal Times",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "min",
        "entity_type": "sensor",
    },
    "4.66": {
        "name": "Minimum Redox Production",
        "device_class": None,
        "state_class": None,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "number",
        "min": 15,
        "max": 100,
        "step": 5,
        "mode": NumberMode.BOX,
    },
    "4.91": {
        "name": "Electrolyzer Production Rate",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    "4.100": {
        "name": "Salt",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "g/l",
        "entity_type": "sensor",
    },
    "4.104": {
        "name": "Electrolyzer Voltage",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "V",
        "entity_type": "sensor",
    },
    "4.105": {
        "name": "Electrolyzer Current",
        "device_class": SensorDeviceClass.CURRENT,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "A",
        "entity_type": "sensor",
    },
    "4.112": {
        "name": "Time Before Next Polarity Reversal",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
    },
    "4.119": {
        "name": "Time Since Polarity Reversal",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
    },
    "4.144": {
        "name": "Salt Preferred Level",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "g/l",
        "entity_type": "number",
        "min": 1.0,
        "max": 5.0,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "5.40": {
        "name": "Salt electrolysis ON/OFF",
        "entity_type": "switch",
        "on_value": "19.17",
        "off_value": "19.18",
        "icon": "mdi:water-opacity",
    },
    "5.41": {
        "name": "Redox Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.195",  # Auto
            "19.115",  # Auto Plus
            "19.106",  # Constant production
        ],
    },
}

# Additional sensor types for Automatic Cl-pH
SENSOR_TYPES_AUTOMATIC_CL_PH = {
    **SENSOR_TYPES_AUTOMATIC,  # Include all base sensors
    "4.33": {
        "name": "Cl Pump Capacity",
        "entity_type": "sensor",
        "pump_capacity": {"standard": "4.33", "pump_6l": "4.218", "condition": "11.70"},
        "entity_category": EntityCategory.DIAGNOSTIC,
    },
    "5.166": {
        "name": "Cl Dosing Operating Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.165": {
        "name": "Cl Pump Running",
        "device_class": BinarySensorDeviceClass.RUNNING,
        "entity_type": "binary_sensor",
        "on_values": ("19.17",),
        "off_values": ("19.18",),
    },
    "5.160": {
        "name": "Cl Pause Runtime",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "19.123",  # 1 hour
            "19.124",  # 2 hours
            "19.125",  # 4 hours
            "19.126",  # 8 hours
            "19.127",  # 12 hours
            "19.128",  # 24 hours
            "19.129",  # 48 hours
        ],
        "mqtt_values": PAUSE_RUNTIME_TEXTS,
    },
    "11.44": {
        "name": "Cl Manual Dosing Active",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    "11.45": {
        "name": "Cl Dosing Paused",
        "device_class": None,
        "entity_type": "binary_sensor",
        "on_values": ("1",),
        "off_values": ("0",),
    },
    "4.90": {
        "name": "Cl Dosing Rate",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "sensor",
    },
    # Daily dosing statistics, added with PoolAccess firmware v1.0.147.
    # Devices on older firmware never publish these topics.
    "4.339": {
        "name": "Cl Dosed Today",
        "device_class": SensorDeviceClass.VOLUME,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 10,
        "unit_of_measurement": "L",
        "entity_type": "sensor",
    },
    # Chlorine dosing on/off, the Cl-pH counterpart of the pH switch 5.42.
    "5.154": {
        "name": "Cl Dosing ON/OFF",
        "entity_type": "switch",
        "on_value": "19.17",
        "off_value": "19.18",
        "icon": "mdi:beaker",
    },
    # Writable daily dosing limit behind the al_cl_dos_limit alarm
    # (e_num_cl_max_daily_dos_in_l_dec1, device default 8.0 l).
    "4.336": {
        "name": "Cl Daily Dosing Limit",
        "device_class": NumberDeviceClass.VOLUME,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "L",
        "entity_type": "number",
        "min": 0.1,
        "max": 50.0,
        "step": 0.1,
        "mode": NumberMode.BOX,
    },
    "4.335": {
        "name": "Cl Dosing Time Today",
        "device_class": SensorDeviceClass.DURATION,
        "state_class": SensorStateClass.TOTAL_INCREASING,
        "coefficient": 1,
        "unit_of_measurement": "s",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    # Raw 230V~ flow input signal from the filter pump. Was previously
    # (misleadingly) named "Flow In Status"; the aggregated status is 5.275.
    "5.28": {
        "name": "Flow In 230V",
        "device_class": BinarySensorDeviceClass.RUNNING,
        "entity_type": "binary_sensor",
        "on_values": ("19.177",),  # Contact closed: 230V signal present
        "off_values": ("19.176",),  # Contact open: no signal
    },
    "5.175": {
        "name": "Cl Adjust Dosing Amount",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "%",
        "entity_type": "select",
        "options": [
            "19.3",  # 0.25x
            "19.4",  # 0.5x
            "19.5",  # 0.75x
            "19.6",  # 1.0x
            "19.7",  # 1.25x
            "19.8",  # 1.5x
            "19.9",  # 2x
            "19.10",  # 3x
            "19.81",  # 5x
            "19.82",  # 10x
        ],
    },
    "5.169": {
        "name": "Cl Canister Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
}

# Sensor types for PM5 Chlorine
SENSOR_TYPES_PM5_CHLORINE = {
    "4.3001": {
        "name": "pH Target",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            6.2,
            6.3,
            6.4,
            6.5,
            6.6,
            6.7,
            6.8,
            6.9,
            7.0,
            7.1,
            7.2,
            7.3,
            7.4,
            7.5,
            7.6,
            7.7,
            7.8,
            7.9,
            8.0,
            8.1,
            8.2,
        ],
    },
    "4.3002": {
        "name": "pH Alert Min",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            5.7,
            5.8,
            5.9,
            6.0,
            6.1,
            6.2,
            6.3,
            6.4,
            6.5,
            6.6,
            6.7,
            6.8,
            6.9,
            7.0,
            7.1,
            7.2,
        ],
    },
    "4.3003": {
        "name": "pH Alert Max",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            7.2,
            7.3,
            7.4,
            7.5,
            7.6,
            7.7,
            7.8,
            7.9,
            8.0,
            8.1,
            8.2,
            8.3,
            8.4,
            8.5,
            8.6,
            8.7,
        ],
    },
    "4.3017": {
        "name": "Setpoint Chlorine",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "mg/l",
        "entity_type": "select",
        "options": [
            0.1,
            0.2,
            0.3,
            0.4,
            0.5,
            0.6,
            0.7,
            0.8,
            0.9,
            1.0,
            1.1,
            1.2,
            1.3,
            1.4,
            1.5,
            1.6,
            1.7,
            1.8,
            1.9,
            2.0,
        ],
    },
    "4.3018": {
        "name": "Lower Alarm threshold Chlorine",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "mg/l",
        "entity_type": "select",
        "options": [
            0.1,
            0.2,
            0.3,
            0.4,
            0.5,
            0.6,
            0.7,
            0.8,
            0.9,
            1.0,
            1.1,
            1.2,
            1.3,
            1.4,
            1.5,
        ],
    },
    "4.3019": {
        "name": "Upper Alarm threshold Chlorine",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "mg/l",
        "entity_type": "select",
        "options": [
            0.4,
            0.5,
            0.6,
            0.7,
            0.8,
            0.9,
            1.0,
            1.1,
            1.2,
            1.3,
            1.4,
            1.5,
            1.6,
            1.7,
            1.8,
            1.9,
            2.0,
            2.1,
            2.2,
            2.3,
            2.4,
            2.5,
            2.6,
            2.7,
            2.8,
            2.9,
            3.0,
        ],
    },
    "4.3049": {
        "name": "Setpoint Redox",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "select",
        "options": [
            950,
            945,
            940,
            935,
            930,
            925,
            920,
            915,
            910,
            905,
            900,
            895,
            890,
            885,
            880,
            875,
            870,
            865,
            860,
            855,
            850,
            845,
            840,
            835,
            830,
            825,
            820,
            815,
            810,
            805,
            800,
            795,
            790,
            785,
            780,
            775,
            770,
            765,
            760,
            755,
            750,
            745,
            740,
            735,
            730,
            725,
            720,
            715,
            710,
            705,
            700,
            695,
            690,
            685,
            680,
            675,
            670,
            665,
            660,
            655,
            650,
            645,
            640,
            635,
            630,
            625,
            620,
            615,
            610,
            605,
            600,
            595,
            590,
            585,
            580,
            575,
            570,
            565,
            560,
            555,
            550,
            545,
            540,
            535,
            530,
            525,
            520,
            515,
            510,
            505,
            500,
            495,
            490,
            485,
            480,
            475,
            470,
            465,
            460,
            455,
            450,
            445,
            440,
            435,
            430,
            425,
            420,
            415,
            410,
            405,
            400,
        ],
    },
    "4.3051": {
        "name": "Redox Alert Min",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "select",
        "options": [
            850,
            845,
            840,
            835,
            830,
            825,
            820,
            815,
            810,
            805,
            800,
            795,
            790,
            785,
            780,
            775,
            770,
            765,
            760,
            755,
            750,
            745,
            740,
            735,
            730,
            725,
            720,
            715,
            710,
            705,
            700,
            695,
            690,
            685,
            680,
            675,
            670,
            665,
            660,
            655,
            650,
            645,
            640,
            635,
            630,
            625,
            620,
            615,
            610,
            605,
            600,
            595,
            590,
            585,
            580,
            575,
            570,
            565,
            560,
            555,
            550,
            545,
            540,
            535,
            530,
            525,
            520,
            515,
            510,
            505,
            500,
            495,
            490,
            485,
            480,
            475,
            470,
            465,
            460,
            455,
            450,
            445,
            440,
            435,
            430,
            425,
            420,
            415,
            410,
            405,
            400,
            395,
            390,
            385,
            380,
            375,
            370,
            365,
            360,
            355,
            350,
            345,
            340,
            335,
            330,
            325,
            320,
            315,
            310,
            305,
            300,
            295,
            290,
            285,
            280,
            275,
            270,
            265,
            260,
            255,
            250,
            245,
            240,
            235,
            230,
            225,
            220,
            215,
            210,
            205,
            200,
        ],
    },
    "4.3053": {
        "name": "Redox Alert Max",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "select",
        "options": [
            995,
            990,
            985,
            980,
            975,
            970,
            965,
            960,
            955,
            950,
            945,
            940,
            935,
            930,
            925,
            920,
            915,
            910,
            905,
            900,
            895,
            890,
            885,
            880,
            875,
            870,
            865,
            860,
            855,
            850,
            845,
            840,
            835,
            830,
            825,
            820,
            815,
            810,
            805,
            800,
            795,
            790,
            785,
            780,
            775,
            770,
            765,
            760,
            755,
            750,
            745,
            740,
            735,
            730,
            725,
            720,
            715,
            710,
            705,
            700,
            695,
            690,
            685,
            680,
            675,
            670,
            665,
            660,
            655,
            650,
            645,
            640,
            635,
            630,
            625,
            620,
            615,
            610,
            605,
            600,
            595,
            590,
            585,
            580,
            575,
            570,
            565,
            560,
            555,
            550,
            545,
            540,
            535,
            530,
            525,
            520,
            515,
            510,
            505,
            500,
        ],
    },
    # T1/T2/T3 temperature alarm thresholds. Officially documented in
    # the PM5 XML/Modbus protocol spec (decimals 1 -> coefficient 10,
    # range 0-50 C).
    "4.3069": {
        "name": "T1 Alert Min",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3070": {
        "name": "T1 Alert Max",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3074": {
        "name": "T2 Alert Min",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3075": {
        "name": "T2 Alert Max",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3079": {
        "name": "T3 Alert Min",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3080": {
        "name": "T3 Alert Max",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 0.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3118": {
        "name": "Heating Setpoint",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 3.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
    },
    "4.3120": {
        "name": "Solar Setpoint",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 3.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
        "enabled_default": False,
    },
    "4.3376": {
        "name": "Whirlpool Setpoint",
        "device_class": NumberDeviceClass.TEMPERATURE,
        "state_class": None,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "number",
        "min": 3.0,
        "max": 50.0,
        "step": 0.5,
        "mode": NumberMode.BOX,
        "enabled_default": False,
    },
    "4.4001": {
        "name": "pH",
        "device_class": SensorDeviceClass.PH,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "4.4008": {
        "name": "Cl",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "mg/l",
        "entity_type": "sensor",
    },
    "4.4022": {
        "name": "Redox",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "mV",
        "entity_type": "sensor",
    },
    "4.4033": {
        "name": "Water Temperature",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "sensor",
    },
    "4.4047": {
        "name": "Battery",
        "device_class": SensorDeviceClass.VOLTAGE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 100,
        "unit_of_measurement": "V",
        "entity_type": "sensor",
    },
    "4.4069": {
        "name": "Air Temperature",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "sensor",
    },
    "4.4071": {
        "name": "Temperature T3",
        "device_class": SensorDeviceClass.TEMPERATURE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 10,
        "unit_of_measurement": "°C",
        "entity_type": "sensor",
    },
    # Balance tank control (BTC) water height, shown as "Tank: x cm" in the
    # device web interface (#53). Raw value assumed unscaled (the display
    # has no decimals); to be confirmed on a live device.
    "4.4129": {
        "name": "Balance Tank Water Height",
        "device_class": SensorDeviceClass.DISTANCE,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": "cm",
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "4.4132": {
        "name": "Active Alarms",
        "device_class": None,
        "state_class": SensorStateClass.MEASUREMENT,
        "coefficient": 1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Heating operating mode. Values verified on a live PM5 Chlorine
    # by @tRoOlos (PR #43).
    # pH dosing operating mode. Values confirmed via MQTT sniffing on a
    # PM5 Chlorine by @BenTT85 (#52) and against the device data model.
    # Topic-specific mqtt_values because 7002 means "Off" here but "Active"
    # in the shared PM5 mapping.
    "5.5017": {
        "name": "pH Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "7002",  # Off
            "7007",  # Auto
        ],
        "mqtt_values": {
            "7002": "Off",
            "7007": "Auto",
        },
    },
    # Chlorine pump operating mode, same Off/Auto op-mode family as pH
    # Mode (5.5017) and Redox Dosing Mode (5.5020). Model-derived; not
    # verifiable on @BenTT85's device (no chlorine pump), but the family
    # is consistent across the op-mode topics (#52).
    "5.5018": {
        "name": "Cl Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "7002",  # Off
            "7007",  # Auto
        ],
        "mqtt_values": {
            "7002": "Off",
            "7007": "Auto",
        },
    },
    # Redox/chlorine dosing operating mode. Confirmed on a PM5 Chlorine
    # by @BenTT85 (#52), same Off/Auto pattern as pH Mode. On his setup
    # this drives the salt electrolysis.
    "5.5020": {
        "name": "Redox Dosing Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "7002",  # Off
            "7007",  # Auto
        ],
        "mqtt_values": {
            "7002": "Off",
            "7007": "Auto",
        },
    },
    "5.5213": {
        "name": "Heating Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "7256",  # Off
            "7254",  # Auto
            "7006",  # Inactive (heating not configured on the device)
        ],
        # Topic-specific because Off and Auto are also used by other PM5 selects.
        "mqtt_values": {
            "7256": "Off",
            "7254": "Auto",
            "7006": "Inactive",
        },
    },
    "5.5427": {
        "name": "Filter Pump Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "select",
        "options": [
            "7389",  # Eco
            "7390",  # Normal
            "7391",  # High
            "7392",  # Auto
            "7393",  # Off
        ],
    },
    # Out buttons are unavailable while the matching "Out x Available"
    # reports No (7004), e.g. when the output is assigned to a function such
    # as backwash; the device then ignores manual Out commands (#55).
    # mode_select adds an "Out x Mode" select (On/Off/Auto) that also shows
    # the current mode; the three buttons stay for existing installations
    # but are disabled by default on new ones.
    "5.5433": {
        "name": "Out 1",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6104",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5434": {
        "name": "Out 2",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6105",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5435": {
        "name": "Out 3",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6106",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5436": {
        "name": "Out 4",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6107",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    # Out 1-10 IDs (buttons, availability, status) match the PM5 web app
    # data model (global_js.js).
    "5.5485": {
        "name": "Out 5",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6108",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5519": {
        "name": "Out 6",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6109",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5553": {
        "name": "Out 7",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6110",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5587": {
        "name": "Out 8",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6111",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5621": {
        "name": "Out 9",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6112",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    "5.5655": {
        "name": "Out 10",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "button",
        "available_topic": "5.6113",
        "mode_select": True,
        "button_enabled_default": False,
        "actions": {
            "On": "7408",
            "Off": "7407",
            "Auto": "7427",
        },
    },
    # Availability sensors for the Out 1-10 buttons.
    # Values: 7003 = Yes (available), 7004 = No (unavailable).
    # Out 1 ID (5.6104) confirmed on a live device, Out 1-10 IDs match the
    # PM5 web app data model.
    "5.6104": {
        "name": "Out 1 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6105": {
        "name": "Out 2 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6106": {
        "name": "Out 3 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6107": {
        "name": "Out 4 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6108": {
        "name": "Out 5 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6109": {
        "name": "Out 6 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6110": {
        "name": "Out 7 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6111": {
        "name": "Out 8 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6112": {
        "name": "Out 9 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6113": {
        "name": "Out 10 Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # User-defined output names (e_text_out1_name ... from the PM5 web app
    # data model), default "Universal 1" ... "Universal 10". Confirmed on a
    # live PM5 (#55): renaming an output updates the name. The name is
    # independent of the function (e.g. backwash) assigned to the output.
    # Disabled by default since the default names add little.
    "6.10534": {
        "name": "Out 1 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10535": {
        "name": "Out 2 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10558": {
        "name": "Out 3 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10559": {
        "name": "Out 4 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10567": {
        "name": "Out 5 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10568": {
        "name": "Out 6 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10569": {
        "name": "Out 7 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10570": {
        "name": "Out 8 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10571": {
        "name": "Out 9 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "6.10572": {
        "name": "Out 10 Name",
        "device_class": None,
        "state_class": None,
        "coefficient": -1,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "entity_category": EntityCategory.DIAGNOSTIC,
        "enabled_default": False,
    },
    "5.6012": {
        "name": "pH Pump Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6013": {
        "name": "Cl Pump Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6015": {
        "name": "Redox Pump Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6064": {
        "name": "pH Canister Level",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6065": {
        "name": "pH Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6066": {
        "name": "Cl Canister Level",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6068": {
        "name": "Redox Canister Level",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6069": {
        "name": "Redox Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # On/off status sensors for the Out 1-10 buttons.
    # Values: 7001 = On, 7002 = Off.
    # Out 1 ID (5.6028) confirmed on a live device, Out 1-10 IDs match the
    # PM5 web app data model.
    "5.6028": {
        "name": "Out 1 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6029": {
        "name": "Out 2 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6030": {
        "name": "Out 3 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6031": {
        "name": "Out 4 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6058": {
        "name": "Out 5 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6059": {
        "name": "Out 6 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6060": {
        "name": "Out 7 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6061": {
        "name": "Out 8 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6062": {
        "name": "Out 9 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6063": {
        "name": "Out 10 Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Current speed of the variable-speed filter pump. Values 7239-7242
    # (Off/Normal/Eco/High) are decoded in sensor.py; they are deliberately
    # NOT in PM5_MQTT_TO_TEXT_MAPPING because Eco/Normal/High exist there
    # with different codes for the Filter Pump Mode select and would corrupt
    # its reverse text-to-code mapping.
    "5.6083": {
        "name": "Filter Pump Current Speed",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6039": {
        "name": "Heating Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # System status sensors — values: 7524 (Ok) / 7526 (Warning)
    "5.6067": {
        "name": "pH System Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6071": {
        "name": "Cl System Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    "5.6072": {
        "name": "Redox System Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
    },
    # Balance tank control (BTC) sensors (#53). IDs and enum values from the
    # Bayrol web app data model. Disabled by default because only overflow
    # pools have a balance tank; Balance Tank Available (7003 = Yes) tells
    # you whether the device reports one.
    "5.6085": {
        "name": "Balance Tank Status",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "5.6086": {
        "name": "Balance Tank Mode",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "enabled_default": False,
    },
    "5.6102": {
        "name": "Balance Tank Available",
        "device_class": None,
        "state_class": None,
        "coefficient": None,
        "unit_of_measurement": None,
        "entity_type": "sensor",
        "enabled_default": False,
    },
}
