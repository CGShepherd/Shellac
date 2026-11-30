"""Current AE-041/SCH109 controls and user-interface engineering model."""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

class ControlsStatus(str, Enum):
    DEFINED="defined"
    ELECTRICALLY_CLOSED="electrically_closed"
    ARCHITECTURE_SELECTED_PROCUREMENT_PARTIAL="architecture_selected_procurement_partial"
    PHYSICAL_HARDWARE_SELECTED="physical_hardware_selected"

DESIGN_STATUS=ControlsStatus.PHYSICAL_HARDWARE_SELECTED

LED_SERIES_RESISTANCE_OHM=8200.0
NOMINAL_RAIL_VOLTAGE_V=17.0
ASSUMED_LED_FORWARD_V=2.4
LED_CURRENT_A=(NOMINAL_RAIL_VOLTAGE_V-ASSUMED_LED_FORWARD_V)/LED_SERIES_RESISTANCE_OHM

EQ_ROTARY_MANUFACTURER="NKK"
EQ_ROTARY_FAMILY="NR01"
EQ_ROTARY_BASE_MPN="NR01105ANG13"
EQ_BASS_MPN="NR01105ANG13-2C"
EQ_TREBLE_MPN="NR01105ANG13-2A"
EQ_ROTARY_DEPTH_BEHIND_PANEL_MM=10.5
EQ_ROTARY_INSTALLED_PANEL_TO_PCB_MM=12.3
EQ_ROTARY_BODY_XY_MM=(10.7,10.7)
EQ_ROTARY_MOUNTING=(
    "PCB through-hole straight-PC NR01 with bracket; AT3009 flanged knob beneath "
    "top cover; no threaded bushing; controlled panel-to-PCB relationship 12.3 mm; "
    "AE-076B direct main-audio-PCB ownership; exact footprint/XY and six-support MCAD migration open"
)

MATRIX_MANUFACTURER="TE Connectivity / Alcoswitch"
MATRIX_MPN="MRJE3404"
MATRIX_MANUFACTURER_PART_NUMBER="1825537-3"
MATRIX_FALLBACK_MPN=None
MATRIX_MOUNTING=(
    "PCB through-hole with separate three-pillar aluminium switch plate carrying actuation loads; "
    "independent PCB support and true TE bushing/retainer/shaft seating must be verified; "
    "exact numbered 15-terminal B.Cu footprint, contact map, MCAD, panel and tolerance HOLD"
)

TOGGLE_MANUFACTURER="NKK"
TOGGLE_MPN="UB226SKG03N-5C"
TOGGLE_MOUNTING=(
    "Direct main-PCB mounting without local raisers; "
    "NKK UB2 panel aperture and actuation require fabrication verification; "
    "exact terminal footprint and electrical pin map remain open"
)

LED_MANUFACTURER="Vishay"
LED_MPN="TLLG4401"
LED_BEZEL_MANUFACTURER="Arcolectric / Bulgin"
LED_BEZEL_MPN="A104700BLACK"

@dataclass(frozen=True, slots=True)
class ControlDefinition:
    identifier:str
    name:str
    control_type:str
    positions:tuple[str,...]
    electrical_function:str
    manufacturer:str
    mpn:str
    channel:str|None=None
    mounting:str="PCB mounted; part-specific upper-cover registration required"
    switching:str="Break-before-make"

@dataclass(frozen=True, slots=True)
class IndicatorDefinition:
    identifier:str
    name:str
    rail:str
    resistor_ohm:float
    nominal_current_a:float
    manufacturer:str=LED_MANUFACTURER
    mpn:str=LED_MPN
    bezel_manufacturer:str=LED_BEZEL_MANUFACTURER
    bezel_mpn:str=LED_BEZEL_MPN
    mounting:str="Audio-chassis top cover, central longitudinal spine, panel-mounted black brass bezel, short flying leads"

BASS_POSITIONS=("FLAT","200 Hz","400 Hz","500 Hz 78","TRUE RIAA")
TREBLE_POSITIONS=("FLAT","1600 Hz","2121 Hz RIAA","3400 Hz","5800 Hz")

CONTROLS=(
    ControlDefinition(
        "SW901L","Bass characteristic L","5-position rotary",BASS_POSITIONS,
        "Independent left-channel selection of the complete SCH103 bass RS+C branches.",
        EQ_ROTARY_MANUFACTURER,EQ_BASS_MPN,"L",EQ_ROTARY_MOUNTING),
    ControlDefinition(
        "SW901R","Bass characteristic R","5-position rotary",BASS_POSITIONS,
        "Independent right-channel selection of the complete SCH103 bass RS+C branches.",
        EQ_ROTARY_MANUFACTURER,EQ_BASS_MPN,"R",EQ_ROTARY_MOUNTING),
    ControlDefinition(
        "SW902L","Treble characteristic L","5-position rotary",TREBLE_POSITIONS,
        "Independent left-channel selection of the SCH103 passive treble networks.",
        EQ_ROTARY_MANUFACTURER,EQ_TREBLE_MPN,"L",EQ_ROTARY_MOUNTING),
    ControlDefinition(
        "SW902R","Treble characteristic R","5-position rotary",TREBLE_POSITIONS,
        "Independent right-channel selection of the SCH103 passive treble networks.",
        EQ_ROTARY_MANUFACTURER,EQ_TREBLE_MPN,"R",EQ_ROTARY_MOUNTING),
    ControlDefinition(
        "SW903","Channel mode","3P4T rotary",
        ("DUAL LEFT","STEREO","L+R MONO","DUAL RIGHT"),
        "Two poles select L/R/MONO_AVG outputs; third pole connects the R 4.7k averaging leg only in L+R, eliminating intentional L-R coupling in other modes.",
        MATRIX_MANUFACTURER,MATRIX_MPN,None,MATRIX_MOUNTING),
    ControlDefinition(
        "SW904","Rumble filter","DPDT latching pushbutton",("BYPASS","IN"),
        "Selects direct or SCH107-filtered path for both channels.",
        TOGGLE_MANUFACTURER,TOGGLE_MPN,None,TOGGLE_MOUNTING),
    ControlDefinition(
        "SW905","Output mute","DPDT latching pushbutton",("RUN","MUTE"),
        "Mechanical DPDT input mute immediately before THAT1646; RUN selects channel-mode signal and MUTE selects 0VA; no relay/timer/comparator architecture.",
        TOGGLE_MANUFACTURER,TOGGLE_MPN,None,TOGGLE_MOUNTING),
)

INDICATORS=(
    IndicatorDefinition("LED901","+17 V","+17V",LED_SERIES_RESISTANCE_OHM,LED_CURRENT_A),
    IndicatorDefinition("LED902","-17 V","-17V",LED_SERIES_RESISTANCE_OHM,LED_CURRENT_A),
)

def validate_controls()->None:
    assert DESIGN_STATUS is ControlsStatus.PHYSICAL_HARDWARE_SELECTED
    assert len(CONTROLS)==7
    assert [len(x.positions) for x in CONTROLS]==[5,5,5,5,4,2,2]
    assert [c.mpn for c in CONTROLS[:4]]==[
        EQ_BASS_MPN,EQ_BASS_MPN,EQ_TREBLE_MPN,EQ_TREBLE_MPN]
    assert all(c.manufacturer==EQ_ROTARY_MANUFACTURER for c in CONTROLS[:4])
    assert all("no threaded bushing" in c.mounting for c in CONTROLS[:4])
    assert CONTROLS[4].mpn==MATRIX_MPN and CONTROLS[4].control_type=="3P4T rotary"
    assert CONTROLS[5].mpn==CONTROLS[6].mpn==TOGGLE_MPN
    assert "three-pillar" in CONTROLS[4].mounting and MATRIX_FALLBACK_MPN is None
    assert all("without local raisers" in c.mounting for c in CONTROLS[5:])
    # AE-076A: retain 8.2 kOhm / 2.4 V design assumption at 17 V;
    # nominal current is ~1.7805 mA and remains intentionally subdued.
    assert 0.0017<LED_CURRENT_A<0.0020
