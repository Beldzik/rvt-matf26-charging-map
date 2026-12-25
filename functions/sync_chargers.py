import json
import os
import urllib.parse
import urllib.request
from decimal import Decimal

from functions.db import table
from functions.towns import town_from_address

OCM_URL = "https://api.openchargemap.io/v3/poi"


def fetch_chargers():
    """Downloads every charger in Serbia from Open Charge Map, as a list of dicts."""
    # TODO: the same URL you called with curl: key, countrycode, maxresults, compact, verbose.
    #       The key comes from os.environ["OCM_API_KEY"], never write it into the code.
    # TODO: download it with urllib.request and return json.load(response)
    raise NotImplementedError


def to_item(charger):
    """One OCM charger (see docs/ocm-primer.json) -> one item for our DynamoDB table."""
    address = charger.get("AddressInfo") or {}
    item = {
        "chargerId": str(charger["ID"]),
        "town": town_from_address(address),
        "townRaw": address.get("Town"),
        "title": address.get("Title"),
        "addressLine1": address.get("AddressLine1"),
        "postcode": address.get("Postcode"),
        "latitude": address.get("Latitude"),
        "longitude": address.get("Longitude"),
        "numberOfPoints": charger.get("NumberOfPoints"),
        "isRecentlyVerified": charger.get("IsRecentlyVerified"),
    }
    item = {key: value for key, value in item.items() if value is not None and value != ""}
    return {key: Decimal(str(value)) if isinstance(value, float) else value for key, value in item.items()}


def handler(event, context):
    # TODO: fetch the chargers, turn each one into an item and write them all into the table.
    #       table.batch_writer() writes many items at once.
    # TODO: return something short to look at in the logs, for example how many chargers were written
    raise NotImplementedError
