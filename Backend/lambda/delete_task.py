import json
import boto3

dynamodb = boto3.resource('dynamodb')
# Use the exact table name from your screenshot
table = dynamodb.Table('ServerlessTable') 

def lambda_handler(event, context):
    try:
        # Extract the ID from the path parameter /{id}
        task_id = event.get('pathParameters', {}).get('id')
        
        if not task_id:
            return {
                'statusCode': 400,
                'headers': {'Access-Control-Allow-Origin': '*'},
                'body': json.dumps('Task ID missing')
            }

        # THE CRITICAL FIX: Use 'taskID' to match your DynamoDB schema
        table.delete_item(
            Key={
                'taskID': task_id 
            }
        )

        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type,Authorization',
                'Access-Control-Allow-Methods': 'DELETE,OPTIONS'
            },
            'body': json.dumps({'message': 'Successfully deleted', 'id': task_id})
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps(f"Database Error: {str(e)}")
        }