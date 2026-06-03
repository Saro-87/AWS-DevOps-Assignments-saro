import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    # Stop instance
    ec2.stop_instances(
        InstanceIds=['i-0a2eab5a66fffc554']
    )

    # Start instance
    ec2.start_instances(
        InstanceIds=['i-0c28dbf825517efa7']
    )

    print("Done")