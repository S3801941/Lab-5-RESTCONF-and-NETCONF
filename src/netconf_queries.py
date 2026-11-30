# In this file, we define various NETCONF queries that can be used to interact with network devices.
# We will then use them to get specific information or configure the devices as needed.
# We wil first create the connection request which will include the Host, port, username, password, hotkey_verify=False, and a timeout = 10.
# I will then use XML-based filters to get the system platform information and the interfaces-status.
# I will then save each RPCs response for further processing in the data/raw/ folder using the names netconf_platform.xml and netconf_interfaces.xml.
# During this entire time I will be logging the action as NETCONF_RPC_OK: PLATFORM and NETCONF_RPC_OK: INTERFACES accordingly.
# If it failes I will have it log the action as NETCONF_RPC_FAIL: PLATFORM or NETCONF_RPC_FAIL: INTERFACES accordingly.
# I will also have it log when the file is writen successfully as RAW_SAVED=netconf_platform.xml or RAW_SAVED=netconf_interfaces.xml accordingly.
# The XML-based filters will be defined as NETCONF_FILTER_PLATFORM and NETCONF_FILTER_INTERFACES.

import ncclient
from ncclient import manager
import logging


NETCONF_FILTER_PLATFORM = """
      <components xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-platform-oper">
        <component>
          <state>
            <description/>
            <version/>
            <serial-no/>
          </state>
        </component>
      </components>
"""

NETCONF_FILTER_INTERFACES = """
    <interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    </interfaces-state>
"""


digitizer = {
    "host": "10.10.20.48",
    "port": 830,
    "username": "developer",
    "password": "C1sco12345",
    "hostkey_verify": False,
    "timeout": 10
}

def get_netconf_connection():

    
    try:
        with manager.connect(**digitizer) as disk:
            if disk.connected:
                print("\nConnected to device")
                hack="NETCONF_RPC_OK: CONNECTION"
                print(hack)
                logging.info(hack)

            # Here we will be calling to get the platform information and interfaces status
            try:
                platform_response = disk.get(filter=("subtree", NETCONF_FILTER_PLATFORM))
                #logging successful platform RPC
                hack="\nNETCONF_RPC_OK: PLATFORM"
                print(hack)
                logging.info(hack)
                with open("data/raw/netconf_platform.xml", "w") as f:
                    f.write(platform_response.xml)
                hack="RAW_SAVED=netconf_platform.xml"
                print(hack)
                logging.info(hack)
            except ncclient.NCClientError as e:
                print(f"Failed to get platform information: {e}")
                hack="NETCONF_RPC_FAIL: PLATFORM"
                print(hack)
                logging.error(hack)

            try:
                interfaces_response = disk.get(filter=("subtree", NETCONF_FILTER_INTERFACES))

                #logging successful interfaces RPC
                hack="\nNETCONF_RPC_OK: INTERFACES"
                print(hack)
                logging.info(hack)
                with open("data/raw/netconf_interfaces.xml", "w") as f:
                    f.write(interfaces_response.xml)
                hack="RAW_SAVED=netconf_interfaces.xml"
                print(hack)
                logging.info(hack)
            except ncclient.NCClientError as e:
                print(f"Failed to get interfaces information: {e}")
                hack="NETCONF_RPC_FAIL: INTERFACES"
                print(hack)
                logging.error(hack)
            
    except ncclient.NCClientError as e:
        print(f"Failed to connect to device: {e}")
        hack="NETCONF_RPC_FAIL: CONNECTION"
        print(hack)
        logging.error(hack)
        return None

