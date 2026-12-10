"""Readies a B2 bucket for direct uploads (staged_upload.py, the admin's stagedUpload.js). Safe to run again.

- CORS: browsers may PUT to the bucket (with a presigned URL; without one B2 refuses). Other rules stay.
- Lifecycle: what is left under incoming/ (a staged file never sent, a duplicate) is hidden after a day and deleted a
  day later. Other rules stay.

Needs B2_KEY_ID, B2_APP_KEY, B2_BUCKET (and B2_ENDPOINT, B2_REGION where the API sets them) and boto3. Run it where
the key lives, e.g. as a one-off Railway service whose variables point at the API's: ${{<api service>.B2_KEY_ID}}.
"""
import base64
import json
import os
import urllib.error
import urllib.request

import boto3

CORS_RULE = {"ID": "direct-upload", "AllowedOrigins": ["*"], "AllowedMethods": ["PUT"], "AllowedHeaders": ["*"],
             "ExposeHeaders": ["ETag"], "MaxAgeSeconds": 3600}
LIFECYCLE_RULE = {"fileNamePrefix": "incoming/", "daysFromUploadingToHiding": 1, "daysFromHidingToDeleting": 1}


def main():
    kid, key, bucket = os.environ["B2_KEY_ID"], os.environ["B2_APP_KEY"], os.environ["B2_BUCKET"]
    endpoint = os.environ.get("B2_ENDPOINT") or "s3.us-east-005.backblazeb2.com"
    endpoint = endpoint if "://" in endpoint else "https://" + endpoint      # Angels keeps it without the scheme
    region = os.environ.get("B2_REGION") or endpoint.split("//")[1].split(".")[1]  # s3.<region>.backblazeb2.com
    s3 = boto3.client("s3", endpoint_url=endpoint, region_name=region, aws_access_key_id=kid, aws_secret_access_key=key)
    try:
        rules = s3.get_bucket_cors(Bucket=bucket)["CORSRules"]
    except s3.exceptions.ClientError as e:
        if e.response["Error"]["Code"].lower() != "nosuchcorsconfiguration":  # B2 spells it NoSuchCorsConfiguration
            raise
        rules = []
    # B2 does not keep rule IDs: ours is known by what it allows
    rules = [r for r in rules if not (r.get("AllowedMethods") == ["PUT"] and r.get("AllowedOrigins") == ["*"])] + [CORS_RULE]
    s3.put_bucket_cors(Bucket=bucket, CORSConfiguration={"CORSRules": rules})
    print("CORS", json.dumps(s3.get_bucket_cors(Bucket=bucket)["CORSRules"]))

    auth = json.load(urllib.request.urlopen(urllib.request.Request(
        "https://api.backblazeb2.com/b2api/v3/b2_authorize_account",
        headers={"Authorization": "Basic " + base64.b64encode(f"{kid}:{key}".encode()).decode()})))
    api, token = auth["apiInfo"]["storageApi"]["apiUrl"], auth["authorizationToken"]

    def call(name, body):
        req = urllib.request.Request(f"{api}/b2api/v3/{name}", method="POST", data=json.dumps(body).encode(),
                                     headers={"Authorization": token})
        try:
            return json.load(urllib.request.urlopen(req))
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{name}: HTTP {e.code} " + " ".join(e.read().decode(errors="replace").split()))

    b = call("b2_list_buckets", {"accountId": auth["accountId"], "bucketName": bucket})["buckets"][0]
    life = [r for r in b.get("lifecycleRules") or [] if r.get("fileNamePrefix") != LIFECYCLE_RULE["fileNamePrefix"]]
    life.append(LIFECYCLE_RULE)
    u = call("b2_update_bucket", {"accountId": auth["accountId"], "bucketId": b["bucketId"], "lifecycleRules": life})
    print("LIFECYCLE", json.dumps(u.get("lifecycleRules")))


if __name__ == "__main__":
    main()
