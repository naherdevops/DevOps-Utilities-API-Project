import boto3
from datetime import datetime, timezone, timedelta

def get_bucket_info():
    """
    This function retrieves information about an S3 bucket.
    """
    s3_client = boto3.client('s3')

    buckets = s3_client.list_buckets()["Buckets"]
    current_date = datetime.now(timezone.utc).astimezone() 
    print(current_date)
    old_buckets = []
    new_buckets = []
    for buckets in buckets:
        bucket_name = buckets['Name']
        creation_date = buckets['CreationDate']
        days_ago_90 = current_date - timedelta(days=90)
        if creation_date < days_ago_90:
            old_buckets.append(bucket_name)
        else:
            new_buckets.append(bucket_name)

    return {
        "total_buckets": len(new_buckets),
        "new_buckets": len(new_buckets),
        "old_buckets_names": len(old_buckets),
        "new_buckets_names": new_buckets,
        "old_buckets_names": old_buckets
    }
        