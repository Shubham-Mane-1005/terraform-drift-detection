import json
import boto3

ec2 = boto3.client("ec2")
dynamodb = boto3.resource("dynamodb")

def lambda_handler(event, context):

    print("Drift Detected")

    instance_id = "i-0f6d1713c77eaf33d"

    ec2.create_tags(
        Resources=[instance_id],
        Tags=[
            {
                "Key": "Name",
                "Value": "Terraform-Server"
            }
        ]
    )

    print("Remediation Completed")

    return {
        "statusCode": 200,
        "body": json.dumps("Drift fixed successfully")
    }