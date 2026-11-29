from urllib import response

import requests
import logging
from src.restconf_queries import restconf_queries

# Setting up logging for the application to log everything to logs/lab5.log
logging.basicConfig(filename="logs/lab5.log", level=logging.INFO)


def main():

    # I am creating the main logic for interacting with RESTCONF API here
    restconf_queries()


if __name__ == "__main__":
    main()


