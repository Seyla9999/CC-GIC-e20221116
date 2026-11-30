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

1. Turning off Block Public Access was not enough. S3 still denies public reads until a bucket policy allows them, so the website endpoint returned **403 Forbidden**. After I added a policy with `Principal` `*`, `Action` `s3:GetObject`, and `Resource` set to my bucket ARN plus `/*`, anyone could read the objects. Opening the same endpoint then showed `index.html`.

2. The file would be **deleted**. The root volume (`Root Volume 1`, `nvme0n1`) is removed when the instance is terminated. **Backup Volume** is an extra volume, so `testfile.txt` stayed on it and could be attached to `instance-2`.

3. `mkfs` creates a new file system and **erases** the disk. On `instance-1` the volume was still raw, so it needed `ext4`. On `instance-2` that file system and `testfile.txt` were already there. Running `mkfs` again would have wiped the file.

4. EFS is a shared network file system. `instance-1` and `instance-3` both mount it over NFS at the same time, through the mount target in their own Availability Zone. An EBS volume is a block disk attached to **one** instance (Multi-Attach was off on Backup Volume), so it had to be detached before `instance-2` could use it. The instances had to sit in the mount-target subnets because each mount target is an IP in one subnet, and the instance uses the target in its own zone (`us-east-1a` and `us-east-1b`).

5. (a) **S3** — website images are objects served over HTTP, which is what the static site already does. (b) **EBS** — a database needs one low-latency disk attached to that server. (c) **EFS** — several web servers can read and write the same folder at the same time.

## Problems and how I solved them (optional)

The lab's example device is `/dev/xvdf`, but `lsblk` on this t3 instance showed the 8 GiB disk as **`nvme1n1`**. I use `/dev/nvme1n1` in `mkfs` and `mount`, and I check `lsblk` again on `instance-2` before mounting, because the name can differ there too.

## AI note (optional)

An AI tool said the attached volume on a t3 is the 8G disk with no mount point, here `nvme1n1`, and that `mkfs` must not be run again on `instance-2`. I checked the first part against screenshot `05-ebs-lsblk.png`: `nvme0n1` is the root disk and `nvme1n1` is the empty 8G disk. The second part is confirmed when `cat testfile.txt` on `instance-2` still prints `This is a test file` after a mount with no `mkfs`.

## Clean up

- [ ] Instances `instance-1`, `instance-2`, `instance-3` terminated.
- [ ] `clab-efs` and **Backup Volume** deleted.
- [ ] Security groups `efs-sg` and `ec2instances-sg` deleted.
- [ ] S3 bucket emptied and deleted.