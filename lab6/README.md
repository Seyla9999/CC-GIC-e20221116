# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** SARITH SEYLA
- **Student ID:** e20221116
- **Learner Lab user name:** SARITH_SEYLA_2
- **Bucket name:** my-bucket-590024484923
- **Date completed:** 18/12/2026

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

<!-- Record the actual uploaded filenames and their resulting S3 folders here. -->

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in `lambda_function.py`.

---

## Questions

1. **What happens from upload to the log line?**

   1. Amazon S3 saves the uploaded file and sends a PUT event to AWS Lambda.
   2. AWS Lambda uses the AWS IAM role `LabRole` to copy the file into a folder for its type, such as `png/`. Then it deletes the original file.
   3. The function counts the files of each type and prints the counts. Amazon CloudWatch Logs shows the output.

2. **Why use only PUT events?**

   The upload creates a PUT event, and the function's copy creates a COPY event. With **All object create events**, the copy would run the function again. It would try to copy the file onto itself, which S3 rejects. Lambda can then retry.

3. **What access does `LabRole` need?**

   - Permission to list, read, write, and delete files in Amazon S3.
   - Permission to write logs to Amazon CloudWatch Logs.

4. **Who runs the code, and what do you pay for?**

   AWS runs the code and manages the servers. Lambda charges are based on how many times the function runs, how long it runs, and how much memory it is given.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.
