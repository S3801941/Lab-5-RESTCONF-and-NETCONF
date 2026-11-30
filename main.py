from urllib import response
import sys
import requests
import logging
from src.restconf_queries import restconf_queries
import src.restconf_queries
from src.netconf_queries import get_netconf_connection
import ncclient
import xml.etree.ElementTree as ET
import src.reports
from src.reports import generate_report


# Setting up logging for the application to log everything to logs/lab5.log
logging.basicConfig(filename="logs/lab5.log", level=logging.INFO)


def main():

    # I am creating the main logic for interacting with RESTCONF API here
    restconf_queries()
    get_netconf_connection()
    generate_report()


if __name__ == "__main__":
    main()


