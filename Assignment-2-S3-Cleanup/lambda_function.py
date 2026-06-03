import boto3
from datetime import datetime, timezone

s3 = boto3.client('s3')

BUCKET_NAME = 'icat-s3-cleanup-demo-341796273562-ap-south-1-an'

def lambda_handler(event, context):

    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    if 'Contents' not in response:
        print("Bucket is empty")
        return

    current_time = datetime.now(timezone.utc)

    for obj in response['Contents']:

        file_age = current_time - obj['LastModified']

        if file_age.days >= 0:

            s3.delete_object(
                Bucket=BUCKET_NAME,
                Key=obj['Key']
            )

            print(f"Deleted File: {obj['Key']}")

    return {
        'statusCode': 200,
        'body': 'Old files deleted successfully'