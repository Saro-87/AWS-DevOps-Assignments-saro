import boto3
from datetime import datetime

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    # Get instance ID from EventBridge event
    instance_id = event['detail']['instance-id']

    # Current date
    launch_date = datetime.now().strftime('%Y-%m-%d')

    # Add tags
    ec2.create_tags(
        Resources=[instance_id],
        Tags=[
            {
                'Key': 'LaunchDate',
                'Value': launch_date
            },
            {
                'Key': 'Environment',
                'Value': 'Development'
            }
        ]
    )

    print(f"Tags added to instance: {instance_id}")

    return {
        'statusCode': 200,
        'body': 'EC2 instance tagged successfully'
    }