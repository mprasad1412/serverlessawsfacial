import json
import boto3
import uuid
from datetime import datetime

# Initialize AWS clients
s3 = boto3.client('s3')
rekognition = boto3.client('rekognition')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('facial-recognition-logs')

def lambda_handler(event, context):
    try:
        # Get bucket and object key from the event
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        
        print(f"Processing image: {key} from bucket: {bucket}")
        
        # Search for faces in the uploaded image against our collection
        response = rekognition.search_faces_by_image(
            CollectionId='employee-faces',
            Image={
                'S3Object': {
                    'Bucket': bucket,
                    'Name': key
                }
            },
            MaxFaces=1,
            FaceMatchThreshold=80
        )
        
        # Process results
        if len(response['FaceMatches']) > 0:
            # Face matched - Employee found
            match = response['FaceMatches'][0]
            employee_id = match['Face']['ExternalImageId']
            confidence = round(match['Similarity'], 2)
            
            result = {
                'status': 'GRANTED',
                'employee': employee_id,
                'confidence': confidence,
                'message': f'Access granted. Employee: {employee_id}'
            }
        else:
            # No match found
            result = {
                'status': 'DENIED',
                'employee': 'Unknown',
                'confidence': 0,
                'message': 'Access denied. Face not recognized.'
            }
        
        # Log to DynamoDB with filename for web interface lookup
        log_entry = {
            'id': str(uuid.uuid4()),
            'filename': key,  # IMPORTANT: This is the key for web lookup
            'timestamp': datetime.now().isoformat(),
            'status': result['status'],
            'employee': result['employee'],
            'confidence': str(result['confidence']),
            'bucket': bucket
        }
        
        table.put_item(Item=log_entry)
        
        print(f"Result: {result}")
        print(f"DynamoDB entry: {log_entry}")
        
        return {
            'statusCode': 200,
            'body': json.dumps(result)
        }
        
    except rekognition.exceptions.InvalidParameterException as e:
        print(f"No face detected in image: {str(e)}")
        
        # Log error to DynamoDB
        error_entry = {
            'id': str(uuid.uuid4()),
            'filename': key,
            'timestamp': datetime.now().isoformat(),
            'status': 'ERROR',
            'employee': 'N/A',
            'confidence': '0',
            'message': 'No face detected in image'
        }
        table.put_item(Item=error_entry)
        
        return {
            'statusCode': 400,
            'body': json.dumps({
                'status': 'ERROR',
                'message': 'No face detected in image'
            })
        }
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'status': 'ERROR',
                'message': str(e)
            })
        }