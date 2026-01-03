# Definition of Oven SCADA L1 I/O indicators
l1_indicators = []

# Definition of Oven SCADA L2 I/O indicators
l2_indicators = [
    {'text_on': "Zone 1 NW\nSafety OK\nPIO:5.0/PIO:5.1",
     'text_off': "Zone 1 NW\nSafety FAULT\nPIO:5.0/PIO:5.1",
      'tag': 'Zone_1_NW_Estop.O1',
      'tag_a': 'Zone_1_NW_Estop.ChannelA',
      'tag_b': 'Zone_1_NW_Estop.ChannelB',
      'not': False,
      'redundant': True
    },
    {'text_on': "Zone 1 SW\nSafety OK\nPIO:5.2/PIO:5.3",
     'text_off': "Zone 1 SW\nSafety FAULT\nPIO:5.2/PIO:5.3",
      'tag': 'Zone_1_SW_Estop.O1',
      'tag_a': 'Zone_1_SW_Estop.ChannelA',
      'tag_b': 'Zone_1_SW_Estop.ChannelB',
      'not': False,
      'redundant': True
    },
    {'text_on': "Zone 1 SE\nSafety OK\nPIO:5.4/PIO:5.5",
     'text_off': "Zone 1 SE\nSafety FAULT\nPIO:5.4/PIO:5.5",
      'tag': 'Zone_1_SE_Estop.O1',
      'tag_a': 'Zone_1_SE_Estop.ChannelA',
      'tag_b': 'Zone_1_SE_Estop.ChannelB',
      'not': False,
      'redundant': True
     },
    {'text_on': "Zone 2 NW\nSafety OK\nPIO:6.0/PIO:6.1",
     'text_off': "Zone 2 NW\nSafety FAULT\nPIO:6.0/PIO:6.1",
      'tag': 'Zone_2_NW_Estop.O1',
      'tag_a': 'Zone_2_NW_Estop.ChannelA',
      'tag_b': 'Zone_2_NW_Estop.ChannelB',
      'not': False,
      'redundant': True
     },
    {'text_on': "Zone 2 NE\nSafety OK\nPIO:6.2/PIO:6.3",
     'text_off': "Zone 2 NE\nSafety FAULT\nPIO:6.2/PIO:6.3",
      'tag': 'Zone_2_NE_Estop.O1',
      'tag_a': 'Zone_2_NE_Estop.ChannelA',
      'tag_b': 'Zone_2_NE_Estop.ChannelB',
      'not': False,
      'redundant': True
     },
     {'text_on': "Zone 2 SE\nSafety OK\nPIO:6.4/PIO:6.5",
     'text_off': "Zone 2 SE\nSafety FAULT\nPIO:6.4/PIO:6.5",
      'tag': 'Zone_2_SE_Estop.O1',
      'tag_a': 'Zone_2_SE_Estop.ChannelA',
      'tag_b': 'Zone_2_SE_Estop.ChannelB',
      'not': False,
      'redundant': True
     },
    {'text_on': "Zone 1 Op Estop\nSafety OK\nPIO:7.0/PIO:7.1",
     'text_off': "Zone 1 Op Estop\nSafety FAULT\nPIO:7.0/PIO:7.1",
      'tag': 'Zone_1_Oper_Estop.O1',
      'tag_a': 'Zone_1_Oper_Estop.ChannelA',
      'tag_b': 'Zone_1_Oper_Estop.ChannelB',
      'not': False,
      'redundant': True
     },
     {'text_on': "Estops OK Oven Belt Safe 1 ON\nLocal:8:O.Pt00.Data",
     'text_off': "Estops FAULT Oven Belt Safe 1 OFF\nLocal:8:O.Pt00.Data",
      'tag': 'Local:8:O.Pt00.Data',
      'not': False,
      'redundant': False
    },
    {'text_on': "Estops OK Oven Belt Safe 2 ON\nLocal:8:O.Pt01.Data",
     'text_off': "Estops FAULT Oven Belt Safe 2 OFF\nLocal:8:O.Pt01.Data",
      'tag': 'Local:8:O.Pt01.Data',
      'not': False,
      'redundant': False
    },
    {'text_on': "Estops OK Steam Belt Safe 1 ON\nLocal:8:O.Pt02.Data",
     'text_off': "Estops FAULT Steam Belt Safe 1 OFF\nLocal:8:O.Pt02.Data",
      'tag': 'Local:8:O.Pt02.Data',
      'not': False,
      'redundant': False
    },
    {'text_on': "Estops OK Steam Belt Safe 2 ON\nLocal:8:O.Pt03.Data",
     'text_off': "Estops FAULT Steam Belt Safe 2 OFF\nLocal:8:O.Pt03.Data",
      'tag': 'Local:8:O.Pt03.Data',
      'not': False,
      'redundant': False
    }
]

# Definition of Oven SCADA L4 I/O indicators
l4_indicators = [
    {'text_on': "Master Safety Relay ON\nLocal:7:I.Data.0",
     'text_off': "Master Safety Relay OFF\nLocal:7:I.Data.0",
      'tag': 'Local:7:I.Data.0',
      'not': False,
      'redundant': False
    },
    {
        'text_on': 'Safe Stop 1 NE ON\nLocal:6:I.Data.0',
        'text_off': 'Safe Stop 1 NE OFF\nLocal:6:I.Data.0',
        'tag': 'Local:6:I.Data.0',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 2 SE ON\nLocal:6:I.Data.1',
        'text_off': 'Safe Stop 2 SE OFF\nLocal:6:I.Data.1',
        'tag': 'Local:6:I.Data.1',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 3 SW ON\nLocal:6:I.Data.2',
        'text_off': 'Safe Stop 3 SW OFF\nLocal:6:I.Data.2',
        'tag': 'Local:6:I.Data.2',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 4 NW ON\nLocal:6:I.Data.3',
        'text_off': 'Safe Stop 4 NW OFF\nLocal:6:I.Data.3',
        'tag': 'Local:6:I.Data.3',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 5 S ON\nLocal:6:I.Data.4',
        'text_off': 'Safe Stop 5 S OFF\nLocal:6:I.Data.4',
        'tag': 'Local:6:I.Data.4',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 6 N ON\nLocal:6:I.Data.5',
        'text_off': 'Safe Stop 6 N OFF\nLocal:6:I.Data.5',
        'tag': 'Local:6:I.Data.5',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 7 E ON\nLocal:6:I.Data.6',
        'text_off': 'Safe Stop 7 E OFF\nLocal:6:I.Data.6',
        'tag': 'Local:6:I.Data.6',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 8 W ON\nLocal:6:I.Data.7',
        'text_off': 'Safe Stop 8 W OFF\nLocal:6:I.Data.7',
        'tag': 'Local:6:I.Data.7',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 8 W ON\nLocal:6:I.Data.7',
        'text_off': 'Safe Stop 8 W OFF\nLocal:6:I.Data.7',
        'tag': 'Local:6:I.Data.7',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Valve Open\nLocal:12:I.Data.13',
        'text_off': 'Main Gas Valve Closed\nLocal:12:I.Data.13',
        'tag': 'Local:12:I.Data.13',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Valve Closed\nLocal:12:I.Data.5',
        'text_off': 'Main Gas Valve Open\nLocal:12:I.Data.5',
        'tag': 'Local:12:I.Data.5',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Low Pressure ON\nLocal:12:I.Data.2',
        'text_off': 'Main Gas Low Pressure OFF\nLocal:12:I.Data.2',
        'tag': 'Local:12:I.Data.2',
        'not': True,
        'redundant': False
    },
    {
        'text_on': 'Main Gas High Pressure ON\nLocal:12:I.Data.3',
        'text_off': 'Main Gas High Pressure OFF\nLocal:12:I.Data.3',
        'tag': 'Local:12:I.Data.3',
        'not': True,
        'redundant': False
    },
    {
        'text_on': 'Infeed Air Pressure ON\nLocal:12:I.Data.0',
        'text_off': 'Infeed Air Pressure OFF\nLocal:12:I.Data.0',
        'tag': 'Local:12:I.Data.0',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Air Pressure ON\nLocal:12:I.Data.1',
        'text_off': 'Discharge Air Pressure OFF\nLocal:12:I.Data.1',
        'tag': 'Local:12:I.Data.1',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner Lockout ON\nLocal:12:I.Data.10',
        'text_off': 'Burner Lockout OFF\nLocal:12:I.Data.10',
        'tag': 'Local:12:I.Data.10',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Purge Active ON\nLocal:12:I.Data.11',
        'text_off': 'Purge Active OFF\nLocal:12:I.Data.11',
        'tag': 'Local:12:I.Data.11',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Purge Complete ON\nLocal:12:I.Data.12',
        'text_off': 'Purge Complete OFF\nLocal:12:I.Data.12',
        'tag': 'Local:12:I.Data.12',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner & Mods ON\nLocal:12:I.Data.14',
        'text_off': 'Burner & Mods OFF\nLocal:12:I.Data.14',
        'tag': 'Local:12:I.Data.14',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Temp Relay OK\nLocal:7:I.Data.14',
        'text_off': 'Infeed Temp Relay FAULT\nLocal:7:I.Data.14',
        'tag': 'Local:7:I.Data.14',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Modutrol Full Open ON\nLocal:12:I.Data.6',
        'text_off': 'Infeed Modutrol Full Open OFF\nLocal:12:I.Data.6',
        'tag': 'Local:12:I.Data.6',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Modutrol Full Closed ON\nLocal:12:I.Data.7',
        'text_off': 'Infeed Modutrol Full Closed OFF\nLocal:12:I.Data.7',
        'tag': 'Local:12:I.Data.7',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Discharge Temp Relay OK\nLocal:7:I.Data.15',
        'text_off': 'Discharge Temp Relay FAULT\nLocal:7:I.Data.15',
        'tag': 'Local:7:I.Data.15',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Modutrol Full Open ON\nLocal:12:I.Data.8',
        'text_off': 'Discharge Modutrol Full Open OFF\nLocal:12:I.Data.8',
        'tag': 'Local:12:I.Data.8',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Modutrol Full Closed ON\nLocal:12:I.Data.9',
        'text_off': 'Discharge Modutrol Full Closed OFF\nLocal:12:I.Data.9',
        'tag': 'Local:12:I.Data.9',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 1 Circulation Fan Overload OK',
        'text_off': 'Burner 1 Circulation Fan Overload FAULT',
        'tag': 'JBT_CircI_Motor_OL_Fault.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 1 Circulation Fan FAULTED',
        'text_off': 'Burner 1 Circulation Fan OK',
        'tag': 'JBT_CircI.Drive_Fault_Input_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 2 Circulation Fan Overload OK',
        'text_off': 'Burner 2 Circulation Fan Overload FAULT',
        'tag': 'JBT_CircD_Motor_OL_Fault.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 2 Circulation Fan FAULTED',
        'text_off': 'Burner 2 Circulation Fan OK',
        'tag': 'JBT_CircD.Drive_Fault_Input_Buff',
        'not': False,
        'redundant': False  
    },
    {
        'text_on': 'Main Conveyor Motor FAULTED',
        'text_off': 'Main Conveyor Motor OK',
        'tag': 'JBT_CNV.Drive_Fault_Input_Buff',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Hood Lift Motor Overload OK\nLocal:7:I.Data.11',
        'text_off': 'Hood Lift Motor Overload FAULT\nLocal:7:I.Data.11',
        'tag': 'JBT_Hood_Lift.OL_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Raised Proximity Switch ON\nLocal:8:I.Data.11',
        'text_off': 'Hood Raised Proximity Switch OFF\nLocal:8:I.Data.11',
        'tag': 'JBT_Hood_Lift.Raised_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Lowered Proximity Switch ON\nLocal:8:I.Data.12',
        'text_off': 'Hood Lowered Proximity Switch OFF\nLocal:8:I.Data.12',
        'tag': 'JBT_Hood_Lift.Lowered_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Raised Proximity Switch ON\nLocal:8:I.Data.11',
        'text_off': 'Hood Raised Proximity Switch OFF\nLocal:8:I.Data.11',
        'tag': 'JBT_Hood_Lift.Raised_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Lowered Proximity Switch ON\nLocal:8:I.Data.12',
        'text_off': 'Hood Lowered Proximity Switch OFF\nLocal:8:I.Data.12',
        'tag': 'JBT_Hood_Lift.Lowered_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood at High Limit ON\nLocal:8:I.Data.11',
        'text_off': 'Hood at High Limit OFF\nLocal:8:I.Data.11',
        'tag': 'Hood_At_High_Limit',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood at Low Limit ON\nLocal:8:I.Data.12',
        'text_off': 'Hood at Low Limit OFF\nLocal:8:I.Data.12',
        'tag': 'Hood_At_Low_Limit',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood In The Middle ON\nLocal:8:I.Data.13',
        'text_off': 'Hood In The Middle OFF\nLocal:8:I.Data.13',
        'tag': 'JBT_Hood_Lift.Seal_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Jacks are In Dock ON\nLocal:8:I.Data.15',
        'text_off': 'Hood Jacks are In Dock OFF\nLocal:8:I.Data.15',
        'tag': 'JBT_Hood_Lift.Screw_Jacks_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Seal Water Level Good\nLocal:7:I.Data.12',
        'text_off': 'Hood Seal Water Level Low\nLocal:7:I.Data.12',
        'tag': 'JBT_Hood_Lift.Seal_Level_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Water Trough Level is Low\nLocal:7:I.Data.13',
        'text_off': 'Water Trough Level is OK\nLocal:7:I.Data.13',
        'tag': 'JBT_Water_Trough.Level_Switch_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'CIP Local Disconnect is ON\nLocal:8:I.Data.2',
        'text_off': 'CIP Local Disconnect is OFF\nLocal:8:I.Data.2',
        'tag': 'JBT_CIPP.Discon_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'CIP Pump Overload OK\nLocal:8:I.Data.0',
        'text_off': 'CIP Pump Overload FAULT\nLocal:8:I.Data.0',
        'tag': 'JBT_CIPP.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Zone 1 is Recieving Chemicals\nLocal:8:I.Data.8',
        'text_off': 'Zone 1 is Not Recieving Chemicals\nLocal:8:I.Data.8',
        'tag': 'CIP_Chemicals_Dispensing',
        'not': False,
        'redundant': False
    }

]

# Definition of Oven SCADA L5 I/O indicators
l5_indicators = [
    {'text_on': "Master Safety Relay ON\nLocal:7:I.Data.0",
     'text_off': "Master Safety Relay OFF\nLocal:7:I.Data.0",
      'tag': 'Local:7:I.Data.0',
      'not': False,
      'redundant': False
    },
    {
        'text_on': 'Safe Stop 1 NE ON\nLocal:6:I.Data.0',
        'text_off': 'Safe Stop 1 NE OFF\nLocal:6:I.Data.0',
        'tag': 'Local:6:I.Data.0',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 2 SE ON\nLocal:6:I.Data.1',
        'text_off': 'Safe Stop 2 SE OFF\nLocal:6:I.Data.1',
        'tag': 'Local:6:I.Data.1',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 3 SW ON\nLocal:6:I.Data.2',
        'text_off': 'Safe Stop 3 SW OFF\nLocal:6:I.Data.2',
        'tag': 'Local:6:I.Data.2',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 4 NW ON\nLocal:6:I.Data.3',
        'text_off': 'Safe Stop 4 NW OFF\nLocal:6:I.Data.3',
        'tag': 'Local:6:I.Data.3',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 5 S ON\nLocal:6:I.Data.4',
        'text_off': 'Safe Stop 5 S OFF\nLocal:6:I.Data.4',
        'tag': 'Local:6:I.Data.4',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 6 N ON\nLocal:6:I.Data.5',
        'text_off': 'Safe Stop 6 N OFF\nLocal:6:I.Data.5',
        'tag': 'Local:6:I.Data.5',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 7 E ON\nLocal:6:I.Data.6',
        'text_off': 'Safe Stop 7 E OFF\nLocal:6:I.Data.6',
        'tag': 'Local:6:I.Data.6',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 8 W ON\nLocal:6:I.Data.7',
        'text_off': 'Safe Stop 8 W OFF\nLocal:6:I.Data.7',
        'tag': 'Local:6:I.Data.7',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Safe Stop 8 W ON\nLocal:6:I.Data.7',
        'text_off': 'Safe Stop 8 W OFF\nLocal:6:I.Data.7',
        'tag': 'Local:6:I.Data.7',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Valve Open\nLocal:12:I.Data.13',
        'text_off': 'Main Gas Valve Closed\nLocal:12:I.Data.13',
        'tag': 'Local:12:I.Data.13',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Valve Closed\nLocal:12:I.Data.5',
        'text_off': 'Main Gas Valve Open\nLocal:12:I.Data.5',
        'tag': 'Local:12:I.Data.5',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Main Gas Low Pressure ON\nLocal:12:I.Data.2',
        'text_off': 'Main Gas Low Pressure OFF\nLocal:12:I.Data.2',
        'tag': 'Local:12:I.Data.2',
        'not': True,
        'redundant': False
    },
    {
        'text_on': 'Main Gas High Pressure ON\nLocal:12:I.Data.3',
        'text_off': 'Main Gas High Pressure OFF\nLocal:12:I.Data.3',
        'tag': 'Local:12:I.Data.3',
        'not': True,
        'redundant': False
    },
    {
        'text_on': 'Infeed Air Pressure ON\nLocal:12:I.Data.0',
        'text_off': 'Infeed Air Pressure OFF\nLocal:12:I.Data.0',
        'tag': 'Local:12:I.Data.0',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Air Pressure ON\nLocal:12:I.Data.1',
        'text_off': 'Discharge Air Pressure OFF\nLocal:12:I.Data.1',
        'tag': 'Local:12:I.Data.1',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner Lockout ON\nLocal:12:I.Data.10',
        'text_off': 'Burner Lockout OFF\nLocal:12:I.Data.10',
        'tag': 'Local:12:I.Data.10',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Purge Active ON\nLocal:12:I.Data.11',
        'text_off': 'Purge Active OFF\nLocal:12:I.Data.11',
        'tag': 'Local:12:I.Data.11',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Purge Complete ON\nLocal:12:I.Data.12',
        'text_off': 'Purge Complete OFF\nLocal:12:I.Data.12',
        'tag': 'Local:12:I.Data.12',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner & Mods ON\nLocal:12:I.Data.14',
        'text_off': 'Burner & Mods OFF\nLocal:12:I.Data.14',
        'tag': 'Local:12:I.Data.14',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Temp Relay OK\nLocal:7:I.Data.14',
        'text_off': 'Infeed Temp Relay FAULT\nLocal:7:I.Data.14',
        'tag': 'Local:7:I.Data.14',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Modutrol Full Open ON\nLocal:12:I.Data.6',
        'text_off': 'Infeed Modutrol Full Open OFF\nLocal:12:I.Data.6',
        'tag': 'Local:12:I.Data.6',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Infeed Modutrol Full Closed ON\nLocal:12:I.Data.7',
        'text_off': 'Infeed Modutrol Full Closed OFF\nLocal:12:I.Data.7',
        'tag': 'Local:12:I.Data.7',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Discharge Temp Relay OK\nLocal:7:I.Data.15',
        'text_off': 'Discharge Temp Relay FAULT\nLocal:7:I.Data.15',
        'tag': 'Local:7:I.Data.15',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Modutrol Full Open ON\nLocal:12:I.Data.8',
        'text_off': 'Discharge Modutrol Full Open OFF\nLocal:12:I.Data.8',
        'tag': 'Local:12:I.Data.8',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Discharge Modutrol Full Closed ON\nLocal:12:I.Data.9',
        'text_off': 'Discharge Modutrol Full Closed OFF\nLocal:12:I.Data.9',
        'tag': 'Local:12:I.Data.9',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 1 Circulation Fan Overload OK',
        'text_off': 'Burner 1 Circulation Fan Overload FAULT',
        'tag': 'JBT_CircI_Motor_OL_Fault.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 1 Circulation Fan FAULTED',
        'text_off': 'Burner 1 Circulation Fan OK',
        'tag': 'JBT_CircI.Drive_Fault_Input_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 2 Circulation Fan Overload OK',
        'text_off': 'Burner 2 Circulation Fan Overload FAULT',
        'tag': 'JBT_CircD_Motor_OL_Fault.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Burner 2 Circulation Fan FAULTED',
        'text_off': 'Burner 2 Circulation Fan OK',
        'tag': 'JBT_CircD.Drive_Fault_Input_Buff',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Main Conveyor Motor FAULTED',
        'text_off': 'Main Conveyor Motor OK',
        'tag': 'JBT_CNV.Drive_Fault_Input_Buff',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Hood Lift Motor Overload OK\nLocal:7:I.Data.11',
        'text_off': 'Hood Lift Motor Overload FAULT\nLocal:7:I.Data.11',
        'tag': 'JBT_Hood_Lift.OL_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Raised Proximity Switch ON\nLocal:8:I.Data.11',
        'text_off': 'Hood Raised Proximity Switch OFF\nLocal:8:I.Data.11',
        'tag': 'JBT_Hood_Lift.Raised_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Lowered Proximity Switch ON\nLocal:8:I.Data.12',
        'text_off': 'Hood Lowered Proximity Switch OFF\nLocal:8:I.Data.12',
        'tag': 'JBT_Hood_Lift.Lowered_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Raised Proximity Switch ON\nLocal:8:I.Data.11',
        'text_off': 'Hood Raised Proximity Switch OFF\nLocal:8:I.Data.11',
        'tag': 'JBT_Hood_Lift.Raised_Prox_Input_BUFF',
        'not': False,   
        'redundant': False
    },
    {
        'text_on': 'Hood Lowered Proximity Switch ON\nLocal:8:I.Data.12',
        'text_off': 'Hood Lowered Proximity Switch OFF\nLocal:8:I.Data.12',
        'tag': 'JBT_Hood_Lift.Lowered_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood at High Limit ON\nLocal:8:I.Data.11',
        'text_off': 'Hood at High Limit OFF\nLocal:8:I.Data.11',
        'tag': 'Hood_At_High_Limit',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood at Low Limit ON\nLocal:8:I.Data.12',
        'text_off': 'Hood at Low Limit OFF\nLocal:8:I.Data.12',
        'tag': 'Hood_At_Low_Limit',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood In The Middle ON\nLocal:8:I.Data.13',
        'text_off': 'Hood In The Middle OFF\nLocal:8:I.Data.13',
        'tag': 'JBT_Hood_Lift.Seal_Prox_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Jacks are In Dock ON\nLocal:8:I.Data.15',
        'text_off': 'Hood Jacks are In Dock OFF\nLocal:8:I.Data.15',
        'tag': 'JBT_Hood_Lift.Screw_Jacks_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Hood Seal Water Level Good\nLocal:7:I.Data.12',
        'text_off': 'Hood Seal Water Level Low\nLocal:7:I.Data.12',
        'tag': 'JBT_Hood_Lift.Seal_Level_Input_BUFF',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Water Trough Level is Low\nLocal:7:I.Data.13',
        'text_off': 'Water Trough Level is OK\nLocal:7:I.Data.13',
        'tag': 'JBT_Water_Trough.Level_Switch_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'CIP Local Disconnect is ON\nLocal:8:I.Data.2',
        'text_off': 'CIP Local Disconnect is OFF\nLocal:8:I.Data.2',
        'tag': 'JBT_CIPP.Discon_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'CIP Pump Overload OK\nLocal:8:I.Data.0',
        'text_off': 'CIP Pump Overload FAULT\nLocal:8:I.Data.0',
        'tag': 'JBT_CIPP.OL_Buff',
        'not': False,
        'redundant': False
    },
    {
        'text_on': 'Zone 1 is Recieving Chemicals\nLocal:8:I.Data.8',
        'text_off': 'Zone 1 is Not Recieving Chemicals\nLocal:8:I.Data.8',
        'tag': 'CIP_Chemicals_Dispensing',
        'not': False,
        'redundant': False
    }

]

# Definition of Oven SCADA L1 Graph enumerators
l1_graphs = {}

# Definition of Oven SCADA L2 Graph enumerators
l2_graphs = {
    'Oven': 
             {
                'zone_1':
                    {'title': 'Oven Zone 1',
                        'ip': '10.23.28.133',
                        'tags': {
                                'ii_setp': 'Oven_1_Temp_PID.SP',
                                'ii_temp':'Oven_1_Temp_PID.PV',
                                'ii_dev_low':'Oven_1_Temp_PID_High_Dev',
                                'ii_dev_high':'Oven_1_Temp_PID_Low_Dev'
                                },
                        'labels': {
                            'ii_setp': ['Oven Zone 1 Setpoint', '#fdfbf9'],
                            'ii_temp': ['Oven Zone 1 Temperature', '#e61919'],
                            'ii_dev_low': ['Oven Zone 1 Deviation Low', '#0000ff'],
                            'ii_dev_high': ['Oven Zone 1 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'ii_setp', 'ii_temp', 'ii_dev_low', 'ii_dev_high']
                    },
                'zone_2':
                    {'title': 'Oven Zone 2',
                        'ip': '10.23.28.133',
                        'tags': {
                                'ii_setp': 'Oven_2_Temp_PID.SP',
                                'ii_temp':'Oven_2_Temp_PID.PV',
                                'ii_dev_low':'Oven_2_Temp_PID_High_Dev',
                                'ii_dev_high':'Oven_2_Temp_PID_Low_Dev'
                                },
                        'labels': {
                            'ii_setp': ['Oven Zone 2 Setpoint', '#fdfbf9'],
                            'ii_temp': ['Oven Zone 2 Temperature', '#e61919'],
                            'ii_dev_low': ['Oven Zone 2 Deviation Low', '#0000ff'],
                            'ii_dev_high': ['Oven Zone 2 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'ii_setp', 'ii_temp', 'ii_dev_low', 'ii_dev_high']
                    },
            },
}

# Definition of Oven SCADA L4 Graph enumerators
l4_graphs = {'infeed': 
             {
                'burner_1':
                    {'title': 'Infeed Oven Burner 1',
                        'ip': '10.23.38.41',
                        'tags': {
                                'ii_setp': 'JBT_TempI.Control_PID.SP',
                                'ii_temp':'JBT_TempI.Temp_Input_Buff',
                                'ii_dev_low':'JBT_TempI.DeviationLow',
                                'ii_dev_high':'JBT_TempI.DeviationHigh'
                                },
                        'labels': {
                            'ii_setp': ['Infeed Burner 1 Setpoint', '#fdfbf9'],
                            'ii_temp': ['Infeed Burner 1 Temperature', '#e61919'],
                            'ii_dev_low': ['Infeed Burner 1 Deviation Low', '#0000ff'],
                            'ii_dev_high': ['Infeed Burner 1 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'ii_setp', 'ii_temp', 'ii_dev_low', 'ii_dev_high']
                    },
                'burner_2':
                    {'title': 'Infeed Oven Burner 2',
                    'ip': '10.23.38.41',
                        'tags': {
                                'id_setp':'JBT_TempD.Control_PID.SP',
                                'id_temp':'JBT_TempD.Temp_Input_Buff',
                                'id_dev_low':'JBT_TempD.DeviationLow',
                                'id_dev_high':'JBT_TempD.DeviationHigh'
                                },
                        'labels': {
                            'id_setp': ['Infeed Burner 2 Setpoint', '#fdfbf9'],
                            'id_temp': ['Infeed Burner 2 Temperature', '#e61919'],
                            'id_dev_low': ['Infeed Burner 2 Deviation Low', '#0000ff'],
                            'id_dev_high': ['Infeed Burner 2 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'id_setp', 'id_temp', 'id_dev_low', 'id_dev_high']
                    },

            },


        'discharge': 
             {
                'burner_1':
                    {'title': 'Discharge Oven Burner 1',
                        'ip': '10.23.38.42',
                        'tags': {
                                'di_setp': 'JBT_TempI.Control_PID.SP',
                                'di_temp':'JBT_TempI.Temp_Input_Buff',
                                'di_dev_low':'JBT_TempI.DeviationLow',
                                'di_dev_high':'JBT_TempI.DeviationHigh'
                                },
                        'labels': {
                            'di_setp': ['Discharge Burner 1 Setpoint', '#fdfbf9'],
                            'di_temp': ['Discharge Burner 1 Temperature', '#e61919'],
                            'di_dev_low': ['Discharge Burner 1 Deviation Low', '#0000ff'],
                            'di_dev_high': ['Discharge Burner 1 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'di_setp', 'di_temp', 'di_dev_low', 'di_dev_high']
                    },
                'burner_2':
                    {'title': 'Discharge Oven Burner 2',
                        'ip': '10.23.38.42',
                        'tags': {
                                'dd_setp':'JBT_TempD.Control_PID.SP',
                                'dd_temp':'JBT_TempD.Temp_Input_Buff',
                                'dd_dev_low':'JBT_TempD.DeviationLow',
                                'dd_dev_high':'JBT_TempD.DeviationHigh'
                                },
                        'labels': {
                            'dd_setp': ['Discharge Burner 2 Setpoint', '#fdfbf9'],
                            'dd_temp': ['Discharge Burner 2 Temperature', '#e61919'],
                            'dd_dev_low': ['Discharge Burner 2 Deviation Low', '#0000ff'],
                            'dd_dev_high': ['Discharge Burner 2 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'dd_setp', 'dd_temp', 'dd_dev_low', 'dd_dev_high']
                    },
            },

        'steam_chamber': 
             {
                'chamber':
                    {'title': 'Steam Chamber',
                    'ip': '10.23.38.78',
                        'tags': {
                                'sc_setp': 'Program:MainProgram.L4SO_CIP_TEMP_SP',
                                'z1_temp':'TT_L4SO_01.EU',
                                'z2_temp':'TT_L4SO_02.EU',
                                'z3_temp':'TT_L4SO_03.EU',
                                'z4_temp':'TT_L4SO_04.EU',
                                'z1_dev_low':'TT_L4SO_01.EULo',
                                'z2_dev_low':'TT_L4SO_02.EULo',
                                'z3_dev_low':'TT_L4SO_03.EULo',
                                'z4_dev_low':'TT_L4SO_04.EULo',
                                'z1_dev_high':'TT_L4SO_01.EUHi',
                                'z2_dev_high':'TT_L4SO_02.EUHi',
                                'z3_dev_high':'TT_L4SO_03.EUHi',
                                'z4_dev_high':'TT_L4SO_04.EUHi',
                                },
                        'labels': {
                            'sc_setp': ['Steam Chamber Temp Setpoint', '#fdfbf9'],
                            'z1_temp': ['Steam Chamber Zone 1 Temperature', '#e61919'],
                            'z1_dev_low': ['Steam Chamber Zone 1Temp Deviation Low', '#0000ff'],
                            'z1_dev_high': ['Steam Chamber Zone 1 Temp Deviation High', '#ffff00'],
                            'z2_temp': ['Steam Chamber Zone 2 Temperature', '#e61919'],
                            'z2_dev_low': ['Steam Chamber Zone 2 Temp Deviation Low', '#0000ff'],
                            'z2_dev_high': ['Steam Chamber Zone 2 Temp Deviation High', '#ffff00'],
                            'z3_temp': ['Steam Chamber Zone 3 Temperature', '#e61919'],
                            'z3_dev_low': ['Steam Chamber Zone 3 Temp Deviation Low', '#0000ff'],
                            'z3_dev_high': ['Steam Chamber Zone 3 Temp Deviation High', '#ffff00'],
                            'z4_temp': ['Steam Chamber Zone 4 Temperature', '#e61919'],
                            'z4_dev_low': ['Steam Chamber Zone 4 Temp Deviation Low', '#0000ff'],
                            'z4_dev_high': ['Steam Chamber Zone 4 Temp Deviation High', '#ffff00'],
                            },
                        'y_axis': 'Temperature (°F) / Level (%)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'sc_setp', 'z1_temp', 'z1_dev_low', 'z1_dev_high',
                                   'z2_temp', 'z2_dev_low', 'z2_dev_high',
                                   'z3_temp', 'z3_dev_low', 'z3_dev_high',
                                   'z4_temp', 'z4_dev_low', 'z4_dev_high']
                    },
            },
        }

# Definition of Oven SCADA L5 Graph enumerators 
l5_graphs = {'infeed': 
             {
                'burner_1':
                    {'title': 'Infeed Oven Burner 1',
                        'ip': '10.23.38.21',
                        'tags': {
                                'ii_setp': 'JBT_TempI.Control_PID.SP',
                                'ii_temp':'JBT_TempI.Temp_Input_Buff',
                                'ii_dev_low':'JBT_TempI.DeviationLow',
                                'ii_dev_high':'JBT_TempI.DeviationHigh'
                                },
                        'labels': {
                            'ii_setp': ['Infeed Burner 1 Setpoint', '#fdfbf9'],
                            'ii_temp': ['Infeed Burner 1 Temperature', '#e61919'],
                            'ii_dev_low': ['Infeed Burner 1 Deviation Low', '#0000ff'],
                            'ii_dev_high': ['Infeed Burner 1 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'ii_setp', 'ii_temp', 'ii_dev_low', 'ii_dev_high']
                    },
                'burner_2':
                    {'title': 'Infeed Oven Burner 2',
                    'ip': '10.23.38.41',
                        'tags': {
                                'id_setp':'JBT_TempD.Control_PID.SP',
                                'id_temp':'JBT_TempD.Temp_Input_Buff',
                                'id_dev_low':'JBT_TempD.DeviationLow',
                                'id_dev_high':'JBT_TempD.DeviationHigh'
                                },
                        'labels': {
                            'id_setp': ['Infeed Burner 2 Setpoint', '#fdfbf9'],
                            'id_temp': ['Infeed Burner 2 Temperature', '#e61919'],
                            'id_dev_low': ['Infeed Burner 2 Deviation Low', '#0000ff'],
                            'id_dev_high': ['Infeed Burner 2 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'id_setp', 'id_temp', 'id_dev_low', 'id_dev_high']
                    },

            },


        'discharge': 
             {
                'burner_1':
                    {'title': 'Discharge Oven Burner 1',
                        'ip': '10.23.38.22',
                        'tags': {
                                'di_setp': 'JBT_TempI.Control_PID.SP',
                                'di_temp':'JBT_TempI.Temp_Input_Buff',
                                'di_dev_low':'JBT_TempI.DeviationLow',
                                'di_dev_high':'JBT_TempI.DeviationHigh'
                                },
                        'labels': {
                            'di_setp': ['Discharge Burner 1 Setpoint', '#fdfbf9'],
                            'di_temp': ['Discharge Burner 1 Temperature', '#e61919'],
                            'di_dev_low': ['Discharge Burner 1 Deviation Low', '#0000ff'],
                            'di_dev_high': ['Discharge Burner 1 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'di_setp', 'di_temp', 'di_dev_low', 'di_dev_high']
                    },
                'burner_2':
                    {'title': 'Discharge Oven Burner 2',
                        'ip': '10.23.38.42',
                        'tags': {
                                'dd_setp':'JBT_TempD.Control_PID.SP',
                                'dd_temp':'JBT_TempD.Temp_Input_Buff',
                                'dd_dev_low':'JBT_TempD.DeviationLow',
                                'dd_dev_high':'JBT_TempD.DeviationHigh'
                                },
                        'labels': {
                            'dd_setp': ['Discharge Burner 2 Setpoint', '#fdfbf9'],
                            'dd_temp': ['Discharge Burner 2 Temperature', '#e61919'],
                            'dd_dev_low': ['Discharge Burner 2 Deviation Low', '#0000ff'],
                            'dd_dev_high': ['Discharge Burner 2 Deviation High', '#ffff00']
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'dd_setp', 'dd_temp', 'dd_dev_low', 'dd_dev_high']
                    },
            },

        'steam_chamber': 
             {
                'chamber':
                    {'title': 'Steam Chamber',
                    'ip': '10.23.38.19',
                        'tags': {
                                'sc_setp': 'Program:MainProgram.L5SO_CIP_TEMP_SP',
                                'z1_temp':'TT_L5SO_01.EU',
                                'z2_temp':'TT_L5SO_02.EU',
                                'z3_temp':'TT_L5SO_03.EU',
                                'z4_temp':'TT_L5SO_04.EU',
                                'z1_dev_low':'TT_L5SO_01.EULo',
                                'z2_dev_low':'TT_L5SO_02.EULo',
                                'z3_dev_low':'TT_L5SO_03.EULo',
                                'z4_dev_low':'TT_L5SO_04.EULo',
                                'z1_dev_high':'TT_L5SO_01.EUHi',
                                'z2_dev_high':'TT_L5SO_02.EUHi',
                                'z3_dev_high':'TT_L5SO_03.EUHi',
                                'z4_dev_high':'TT_L5SO_04.EUHi',
                                },
                        'labels': {
                            'sc_setp': ['Steam Chamber Temp Setpoint', '#fdfbf9'],
                            'z1_temp': ['Steam Chamber Zone 1 Temperature', '#e61919'],
                            'z1_dev_low': ['Steam Chamber Zone 1Temp Deviation Low', '#0000ff'],
                            'z1_dev_high': ['Steam Chamber Zone 1 Temp Deviation High', '#ffff00'],
                            'z2_temp': ['Steam Chamber Zone 2 Temperature', '#e61919'],
                            'z2_dev_low': ['Steam Chamber Zone 2 Temp Deviation Low', '#0000ff'],
                            'z2_dev_high': ['Steam Chamber Zone 2 Temp Deviation High', '#ffff00'],
                            'z3_temp': ['Steam Chamber Zone 3 Temperature', '#e61919'],
                            'z3_dev_low': ['Steam Chamber Zone 3 Temp Deviation Low', '#0000ff'],
                            'z3_dev_high': ['Steam Chamber Zone 3 Temp Deviation High', '#ffff00'],
                            'z4_temp': ['Steam Chamber Zone 4 Temperature', '#e61919'],
                            'z4_dev_low': ['Steam Chamber Zone 4 Temp Deviation Low', '#0000ff'],
                            'z4_dev_high': ['Steam Chamber Zone 4 Temp Deviation High', '#ffff00'],
                            },
                        'y_axis': 'Temperature (°F) / Level (%)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'sc_setp', 'z1_temp', 'z1_dev_low', 'z1_dev_high',
                                   'z2_temp', 'z2_dev_low', 'z2_dev_high',
                                   'z3_temp', 'z3_dev_low', 'z3_dev_high',
                                   'z4_temp', 'z4_dev_low', 'z4_dev_high']
                    },
            },
        }

# Definition of aerofreeze SCADA L4 Graph enumerators
l4_aero_graphs = {
    'AeroFreezer': 
             {
                'temps':
                    {'title': 'AeroFreezer Temperatures',
                        'ip': '10.23.38.242',
                        'tags': {
                                'pre_cool': 'TE_PreCool_AirTempValue',
                                'infeed':'TE_Infeed_AirTempValue',
                                'mid_point':'TE_MidPoint_AirTempValue',
                                'discharge':'TE_FrzDischarge_AirTempValue',
                                'suction1':'TE_FrzSuction_1_TempValue',
                                'suction2':'TE_FrzSuction_2_TempValue',
                                'ambient':'TE_AmbientAir01Value'
                                },
                        'labels': {
                            'pre_cool': ['Aerofreeze Pre Cool Temperature', '#fdfbf9'],
                            'infeed': ['Aerofreeze Infeed Temperature', '#ff00ff'],
                            'mid_point': ['Aerofreeze Mid Point Temperature', '#0000ff'],
                            'discharge': ['Aerofreeze Discharge Temperature', '#ffff00'],
                            'suction1': ['Aerofreeze Suction 1 Temperature', '#00ff00'],
                            'suction2': ['Aerofreeze Suction 2 Temperature', '#00ffff'],
                            'ambient': ['Aerofreeze Ambient Temperature', '#e61919'],
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'pre_cool', 'infeed', 'mid_point', 'discharge', 'suction1', 'suction2', 'ambient']
                    },

                'CIP':
                    {'title': 'CIP Trends',
                        'ip': '10.23.38.242',
                        'tags': {
                                'sup_cond': 'Flt_CIP01_SupplyConductivity',
                                'ret_cond':'Flt_CIP01_ReturnConductivity',
                                'tank1_psi':'Flt_CIP01_Tank_Pressure',
                                'tank2_psi':'Flt_CIP02_Tank_Pressure',
                                },
                        'labels': {
                            'sup_cond': ['CIP Supply Conductivity', '#fdfbf9'],
                            'ret_cond': ['CIP Return Conductivity', '#ff00ff'],
                            'tank1_psi': ['CIP Tank 1 Pressure', '#0000ff'],
                            'tank2_psi': ['CIP Tank 2 Pressure', '#ffff00'],
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'sup_cond', 'ret_cond', 'tank1_psi', 'tank2_psi']
                    },
            },
            
}

# Definition of aerofreeze SCADA L5 Graph enumerators
l5_aero_graphs = {
    'AeroFreezer': 
             {
                'temps':
                    {'title': 'AeroFreezer Temperatures',
                        'ip': '10.23.38.232',
                        'tags': {
                                'pre_cool': 'TE_PreCool_AirTempValue',
                                'infeed':'TE_Infeed_AirTempValue',
                                'mid_point':'TE_MidPoint_AirTempValue',
                                'discharge':'TE_FrzDischarge_AirTempValue',
                                'suction1':'TE_FrzSuction_1_TempValue',
                                'suction2':'TE_FrzSuction_2_TempValue',
                                'ambient':'TE_AmbientAir01Value'
                                },
                        'labels': {
                            'pre_cool': ['Aerofreeze Pre Cool Temperature', '#fdfbf9'],
                            'infeed': ['Aerofreeze Infeed Temperature', '#ff00ff'],
                            'mid_point': ['Aerofreeze Mid Point Temperature', '#0000ff'],
                            'discharge': ['Aerofreeze Discharge Temperature', '#ffff00'],
                            'suction1': ['Aerofreeze Suction 1 Temperature', '#00ff00'],
                            'suction2': ['Aerofreeze Suction 2 Temperature', '#00ffff'],
                            'ambient': ['Aerofreeze Ambient Temperature', '#e61919'],
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'pre_cool', 'infeed', 'mid_point', 'discharge', 'suction1', 'suction2', 'ambient']
                    },

                'CIP':
                    {'title': 'CIP Trends',
                        'ip': '10.23.38.232',
                        'tags': {
                                'sup_cond': 'Flt_CIP01_SupplyConductivity',
                                'ret_cond':'Flt_CIP01_ReturnConductivity',
                                'tank1_psi':'Flt_CIP01_Tank_Pressure',
                                'tank2_psi':'Flt_CIP02_Tank_Pressure',
                                },
                        'labels': {
                            'sup_cond': ['CIP Supply Conductivity', '#fdfbf9'],
                            'ret_cond': ['CIP Return Conductivity', '#ff00ff'],
                            'tank1_psi': ['CIP Tank 1 Pressure', '#0000ff'],
                            'tank2_psi': ['CIP Tank 2 Pressure', '#ffff00'],
                            },
                        'y_axis': 'Temperature (°F)',
                        'x_axis': "Time In Seconds Of the Day",
                        'graph': None,
                        'header': ['seconds', 'sup_cond', 'ret_cond', 'tank1_psi', 'tank2_psi']
                    },
            },
            
}