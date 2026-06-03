import boto3
from datetime import datetime, timezone, timedelta
ec2 = boto3.client('ec2')
# Your EBS Volume ID
VOLUME_ID = 'vol-0183ff96376a1b355'
def lambda_handler(event, context):
    # Create Snapshot
    snapshot = ec2.create_snapshot(
        VolumeId=VOLUME_ID,
       Description='Automated EBS Snapshot'
    )
    snapshot_id = snapshot['SnapshotId']
    print(f"Snapshot Created: {snapshot_id}")
    # Get all snapshots owned by your AWS account
    snapshots = ec2.describe_snapshots(
       OwnerIds=['self']
    )
    current_time = datetime.now(timezone.utc)
    # Delete snapshots older than 30 days
    for snap in snapshots['Snapshots']:
        snapshot_age = current_time - snap['StartTime']
        if snapshot_age.days > 30:
            try:
                ec2.delete_snapshot(
                    SnapshotId=snap['SnapshotId']
                )
                print(f"Deleted Snapshot: {snap['SnapshotId']}")
            except Exception as e:
                print(f"Error deleting snapshot {snap['SnapshotId']}: {str(e)}")
    return {
        'statusCode': 200,
        'body': 'Snapshot automation completed'
    }
