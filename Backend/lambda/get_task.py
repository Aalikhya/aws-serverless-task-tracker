import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ServerlessTable')

def lambda_handler(event, context):
    response = table.scan()

    return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Authorization,Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
        },
        "body": json.dumps({
            "tasks": response["Items"]
        })
    }