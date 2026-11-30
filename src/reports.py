# In this module we will be generating reports from various data sources such as JSON and XML files.
# The generate_report function will serve as the main entry point for creating these reports.
# It will read data from the specified sources, process it, and generate a consolidated report.
#
# The module uses the json and xml.etree.ElementTree libraries to handle JSON and XML data respectively.
# Logging is used to provide feedback on the report generation process.
#
# Future enhancements may include support for additional data formats and more complex report generation logic.


import json
import os
import logging
import xml.etree.ElementTree as ET

clue = "data/raw/restconf_hostname.json"
tron = "data/raw/restconf_int_description.json"
flynn = "data/raw/netconf_platform.xml"
Sam = "data/raw/netconf_interfaces.xml"

def generate_report():

    report_data = {}

    # Read JSON data
    if os.path.exists(clue):
        with open(clue, "r") as f:
            report_data["hostname"] = json.load(f)
    if os.path.exists(tron):
        with open(tron, "r") as f:
            report_data["int_description"] = json.load(f)

    # Read XML data for netconf platform
    
    # In this section I want to parse out the following data from the netconf platform XML:
    # - device model
    # - device OS version
    # - device serial number

    if os.path.exists(flynn):
        tree = ET.parse(flynn)
        root = tree.getroot()
        report_data["device_model"] = root.findtext(".//device/model")
        report_data["device_os_version"] = root.findtext(".//device/os_version")
        report_data["device_serial_number"] = root.findtext(".//device/serial_number")

    # in this section I want to parse out the following data from the netconf interfaces XML:
    # - interface name
    # - interface status

    if os.path.exists(Sam):
        tree = ET.parse(Sam)
        root = tree.getroot()
        interfaces = []
        for intf in root.findall(".//interface"):
            interface_data = {
                "name": intf.findtext("name"),
                "status": intf.findtext("status")
            }
            interfaces.append(interface_data)
        report_data["interfaces"] = interfaces

    # Now that the report data has been collected from all sources, we can save it to data/report/ as lab5_report.txt
    os.makedirs("data/report", exist_ok=True)
    with open("data/report/lab5_report.txt", "w") as f:
        json.dump(report_data, f, indent=4)