EC2 Auto Start/Stop
Objective
Automatically start and stop EC2 instances using AWS Lambda and Boto3.
Services Used
•	AWS Lambda
•	Amazon EC2
•	CloudWatch
•	IAM
•	Python (Boto3)
Features
•	Stop EC2 instance automatically
•	Start EC2 instance automatically
•	CloudWatch logging enabled
EC2 Instances Used
•	Stop Instance:
o	i-0a2eab5a66fffc554
•	Start Instance:
o	i-0c28dbf825517efa7
Lambda Function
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

Steps Performed
1.	Created AWS Lambda function
2.	Added Python Boto3 code
3.	Attached IAM Role permissions
4.	Tested Lambda function
5.	Verified CloudWatch logs
6.	Verified EC2 instance status
IAM Permissions
•	AmazonEC2FullAccess
•	AWSLambdaBasicExecutionRole
Output
•	One EC2 instance stopped automatically
•	One EC2 instance started automatically
Screenshots
Screenshots are available inside the screenshots folder.

