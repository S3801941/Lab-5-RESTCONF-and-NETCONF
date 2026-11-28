# In this python file we will be preforming two RESTCONF get requests.
# These two get requests will be to get the system hostname and the interface GigabiteEthernet1 IP.
# For these calls, as mentioned above I will be using RESTCONF to make the requests and to get a JSON response from the device.
# I will be using the base URL of https://<host>/restconf/data/ with the basic auth to get into the device.
# I will also be using the header {'Accept': 'application/yang-data+json'} along with the timeout = 10 and a verify = False.
# The request will be made with a try/except code making it so if an HTTP error occures the code will naturally follow a predetermaned path.
# Once I get the response from the device, I will send the JSON data to the data/resonconf folder named restconf_hostname.json and restconf_int_ip.json respectively.
# Through out this entire process I will also be logging the success and failures that happen.
# These logs will be CONNECT_OK: RESTCONF, RESTCONF_REQ_OK:HOSTNAME or RESTCONF_REQ_OK:INT_IP if successful.
# If the connection is non-successful we will use either CONNECT_FAIL: RESTCONF, RESTCONF_REQ_FAILURE:HOSTNAME or RESTCONF_REQ_OK:INT_IP.
# Lastly, once I save eache response to a file we will use the log RAW_SAVED=restconf_hotsname.json or RAW_SAVED=restconf_int_ip.json.
# With all that layed out lets get coding.

import requests
from requests.auth import HTTPBasicAuth
import logging
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# I am not using the traditional catalyst 8000v always on cisco environment for this lab because it is currently broken.
# Instead I am using the Catalyst 8000v On Demand reserved environment in order to finish the lab properly.

master_control="10.10.20.40"
tron=HTTPBasicAuth('developer', 'C1sco12345')
input_output=443
dumont={"Accept": "application/yang-data+json"}


