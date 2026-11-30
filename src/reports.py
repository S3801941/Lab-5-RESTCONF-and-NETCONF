# In this module we will be generating reports from various data sources such as JSON and XML files.
# The generate_report function will serve as the main entry point for creating these reports.
# It will read data from the specified sources, process it, and generate a consolidated report in a text file.
#
# In this text file I will have it organized with the restconf and netconf data clearly separated and labeled.
# The RESTCONF will be first providing the hostname and interface GigabitEthernet1 description.
# If this is parsed correctly I will log it in the system as PARSE_JSON_OK.
#
# The NETCONF section will follow, providing platform details and interface statuses.
# If this is parsed correctly I will log it in the system as PARSE_XML_OK.
# 
# With this parsed correctly I will create a f-string containing the consolidated report content.
# I will then save this f-string content to a text file.
# Once the report is saved to data/reports/ as lab5_report.txt I will log it in the system as REPORT_SAVED=LAB5_report.txt


import json
import os
import logging
import xml.etree.ElementTree as ET

clue = "data/raw/restconf_hostname.json"
tron = "data/raw/restconf_int_description.json"
flynn = "data/raw/netconf_platform.xml"
Sam = "data/raw/netconf_interfaces.xml"

def generate_report():

    # Parse RESTCONF JSON data for hostname and interface description seperately
    perfect_system = {}
    rinzler = {}
    with open(clue) as f:
        perfect_system = json.load(f)
    with open(tron) as f:
        rinzler = json.load(f)

    hack="PARSE_JSON_OK"
    print(hack)
    logging.info(hack)

    # In this first section we will be parsing out netconf_interfaces.xml to get the interface, description, admin status and operational status.
    iterface_ns = {'if': 'urn:ietf:params:xml:ns:yang:ietf-interfaces'}
    Marv = []
    root = ET.parse(Sam).getroot()

    for interface in root.findall('.//if:interface', namespaces=iterface_ns):
        Marv.append({
            'name': interface.findtext('if:name', namespaces=iterface_ns),
            'description': interface.findtext('if:description', default='No Description', namespaces=iterface_ns),
            'oper-status': interface.findtext('if:oper-status', namespaces=iterface_ns),
            'admin-status': interface.findtext('if:admin-status', namespaces=iterface_ns)
        })

    # In this section we will be parsing out netconf_platform.xml to get the platform details.
    # The details we want are the platform name, software version, and serial number.
    platform_ns = {'p': 'http://cisco.com/ns/yang/Cisco-IOS-XE-platform-oper'}
    quorra = []
    root = ET.parse(flynn).getroot()
    for component in root.findall('.//p:component', namespaces=platform_ns):
        quorra.append({
            'description': component.findtext('p:state/p:description', default='No Description', namespaces=platform_ns),
            'version': component.findtext('p:state/p:version', default='No Version', namespaces=platform_ns),
            'serial_no': component.findtext('p:state/p:serial-no', default='No Serial No', namespaces=platform_ns)
        })


    hack="PARSE_XML_OK"
    print(hack)
    logging.info(hack)

    # Create the consolidated report content as a f-string
    report_content = f"""
RESTCONF:
Hostname: {perfect_system['Cisco-IOS-XE-native:hostname']}
Interface GigabitEthernet1 Description: {rinzler['Cisco-IOS-XE-native:description']}

NETCONF:
Platform Component:
"""
    for component in quorra:
        report_content += (
            f"Description: {component['description']},"
            f"Version: {component['version']}, "
            f"Serial No: {component['serial_no']}\n"
        )
    for interface in Marv:
        report_content += f"Name: {interface['name']}, Description: {interface['description']}, Operational Status: {interface['oper-status']}, Admin Status: {interface['admin-status']}\n"

    # Save the report to a text file
    report_path = "data/reports/lab5_report.txt"
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, 'w') as f:
        f.write(report_content)

    hack = "REPORT_SAVED=LAB5_report.txt"
    print(hack)
    logging.info(hack)
