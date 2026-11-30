"""R02 NKK manufacturer terminal contracts.

NR01: common C, detents 1 through 5.
UB226: raised 1-3 / 4-6; down 1-2 / 4-5.
Physical PCB installation and release remain held.
"""

SYMBOL_DEFINITIONS = {'Bass_Select_Block': ('NKK_NR01_Bass_Physical', {'COMMON': 'C', 'OUT': '1', 'B200': '2', 'B400': '3', 'B500': '4', 'RIAA': '5'}), 'Treble_Select_Block': ('NKK_NR01_Treble_Physical', {'COMMON': 'C', 'T1600': '2', 'T2121': '3', 'T3400': '4', 'T5800': '5'}), 'Switch_Bypass_Block': ('NKK_UB226_Rumble_Physical', {'L_DIRECT': '3', 'L_FILTER': '2', 'R_DIRECT': '6', 'R_FILTER': '5', 'L_OUT': '1', 'R_OUT': '4'}), 'Switch_Mute_Block': ('NKK_UB226_Mute_Physical', {'L_SIGNAL': '3', 'L_MUTE': '2', 'R_SIGNAL': '6', 'R_MUTE': '5', 'L_OUT': '1', 'R_OUT': '4'})}
REFERENCE_TYPES = {'SW3001': 'Bass_Select_Block', 'SW3501': 'Bass_Select_Block', 'SW3002': 'Treble_Select_Block', 'SW3502': 'Treble_Select_Block', 'SW1071': 'Switch_Bypass_Block', 'SW801': 'Switch_Mute_Block'}
LEGACY_TO_PHYSICAL = {'Bass_Select_Block': {'1': 'C', '2': '1', '3': '2', '4': '3', '5': '4', '6': '5'}, 'Treble_Select_Block': {'1': 'C', '2': '2', '3': '3', '4': '4', '5': '5'}, 'Switch_Bypass_Block': {'1': '3', '2': '2', '3': '6', '4': '5', '5': '1', '6': '4'}, 'Switch_Mute_Block': {'1': '3', '2': '2', '3': '6', '4': '5', '5': '1', '6': '4'}}

NR01_CONTACTS = tuple(("C", str(n)) for n in range(1, 6))

UB226_CONTACTS = {
    "raised": (("1", "3"), ("4", "6")),
    "down": (("1", "2"), ("4", "5")),
}

BASS_STATES = ("FLAT", "200", "400", "500", "RIAA")
TREBLE_STATES = ("FLAT", "1600", "2121", "3400", "5800")
RUMBLE_STATES = ("BYPASS", "IN")
MUTE_STATES = ("RUN", "MUTE")

NR01_SOURCE = (
    "https://www.nkkswitches.com/pdf/CN-0313%20NR01%20Rotaries.pdf"
)
UB226_SOURCE = (
    "https://www.alldatasheet.com/html-pdf/280479/"
    "NKK/UB226SKG03N-5C/195/3/UB226SKG03N-5C.html"
)
