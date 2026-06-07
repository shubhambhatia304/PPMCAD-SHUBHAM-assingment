import boto3


ec2 = boto3.client("ec2")


def get_instance_ids_by_action(action_value):
    response = ec2.describe_instances(
        Filters=[
            {"Name": "tag:Action", "Values": [action_value]},
            {
                "Name": "instance-state-name",
                "Values": ["pending", "running", "stopping", "stopped"],
            },
        ]
    )

    instance_ids = []
    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instance_ids.append(instance["InstanceId"])

    return instance_ids


def lambda_handler(event, context):
    auto_stop_instances = get_instance_ids_by_action("Auto-Stop")
    auto_start_instances = get_instance_ids_by_action("Auto-Start")

    stopped_instances = []
    started_instances = []

    if auto_stop_instances:
        ec2.stop_instances(InstanceIds=auto_stop_instances)
        stopped_instances = auto_stop_instances
        print(f"Stopped instances: {stopped_instances}")
    else:
        print("No instances found with Action=Auto-Stop")

    if auto_start_instances:
        ec2.start_instances(InstanceIds=auto_start_instances)
        started_instances = auto_start_instances
        print(f"Started instances: {started_instances}")
    else:
        print("No instances found with Action=Auto-Start")

    return {
        "statusCode": 200,
        "stopped_instances": stopped_instances,
        "started_instances": started_instances,
    }

