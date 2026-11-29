from urllib import response

import requests
import logging
from src.restconf_queries import restconf_queries
from src.netconf_queries import get_netconf_connection

# Setting up logging for the application to log everything to logs/lab5.log
logging.basicConfig(filename="logs/lab5.log", level=logging.INFO)


def main():

    # I am creating the main logic for interacting with RESTCONF API here
    restconf_queries()
    get_netconf_connection()


if __name__ == "__main__":
    main()


