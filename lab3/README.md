# Cloud Lab 3 Submission — AWS Storage Options

Copy this template to `cc-lab-YOUR_ID/lab3/README.md` in your own repository. Follow [the instructions](lab3-instruction.md). Put your screenshots in `lab3/images/` with the file names below.

- **Student name:** SARITH Seyla
- **Student ID:** e20221116
- **Learner Lab user name:** SARITH_SEYLA
- **Date completed:** 30/November/2026

---

## Part 2.1 — Amazon S3

### Bucket list

![S3 bucket list](images/01-s3-bucket-list.png)

### Uploaded files

![Objects in the bucket](images/02-s3-objects.png)

### Static website

![Static website in the browser](images/03-s3-website.png)

---

## Part 2.2 — Amazon EBS

### Volumes page

![Backup Volume in use](images/04-ebs-volumes.png)

### Attached volume (`lsblk`)

![lsblk output](images/05-ebs-lsblk.png)

Which device name did your volume get (`xvdf`, `nvme1n1`, ...)?

**`nvme1n1`**. `instance-1` is a t3, so the extra 8 GiB disk shows up as an NVMe device. In `lsblk` the root disk is `nvme0n1` (mounted on `/`) and **Backup Volume** is `nvme1n1`: 8G, no partitions, and no mount point.

### File read on instance-2

![testfile.txt on instance-2](images/06-ebs-second-instance.png)

---

## Part 2.3 — Amazon EFS

### File system and mount targets

![clab-efs and its mount targets](images/07-efs-file-system.png)

### File created on instance-1

![Writing the file on instance-1](images/08-efs-write.png)

### File listed on instance-3

![Reading the file on instance-3](images/09-efs-read.png)

---

## Questions

1. After you turned on static website hosting, the endpoint first answered **403 Forbidden**. Why, and what changed after you added the bucket policy?
2. `testfile.txt` was still there after you moved **Backup Volume** to `instance-2`. What would have happened to a file saved on `instance-1`'s **root** volume after terminating `instance-1`?
3. Why did you run `mkfs` on `instance-1` but not on `instance-2`?
4. Why could `instance-1` and `instance-3` use the EFS file system at the same time, when an EBS volume had to be detached first? Why did they have to be in the subnets of the mount targets?
5. For each need, choose S3, EBS or EFS and give one reason: (a) a website's images, (b) the disk of a database server, (c) a folder shared by several web servers.

## Answers

1. The request lacked permission to read the objects. The public-read policy allowed the required access.

2. The data was stored on the separate EBS volume. A root volume, by contrast, is normally deleted upon instance termination if DeleteOnTermination is enabled

3. The filesystem was already created. Formatting again could destroy its data.

4. EFS is a shared network filesystem designed for concurrent access. Mount targets provide network connectivity. Using a mount target in the client's Availability Zone is recommended, but clients do not strictly have to be in the same subnet if network connectivity permits.

5. (a) **S3** — Website images   
   (b) **EBS** — Database server disk 
    (c) **EFS** — Folder shared by web servers

## Clean up

- [x] Instances `instance-1`, `instance-2`, `instance-3` terminated.
- [x] `clab-efs` and **Backup Volume** deleted.
- [x] Security groups `efs-sg` and `ec2instances-sg` deleted.
- [x] S3 bucket emptied and deleted.