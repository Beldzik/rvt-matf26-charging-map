from boto3.dynamodb.conditions import Key

from functions.db import table
from functions.responses import json_response
from functions.towns import normalize_town


def handler(event, context):
    town = normalize_town((event.get("queryStringParameters") or {}).get("town"))
    if not town:
        return json_response(400, {"error": "Add ?town=<town name> to the address, for example"})

    result = table.query(IndexName="TownIndex", KeyConditionExpression=Key("town").eq(town))
    print(f"Town {town!r} Count: {result['Count']} ScannedCount: {result['ScannedCount']}")
    return json_response(200, {"town": town, "count": result["Count"], "chargers": result["Items"]})
