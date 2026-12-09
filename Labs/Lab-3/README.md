# CPEG-671 PenTest Report: Student Setup Guide (Kali VM)

This guide walks you through running the class pentest reporting tool (a customized
PeTeReport) inside your Kali VM, and setting up the customer, product and report you
will use for the final exam.

**Join the discord server for help: [https://discord.gg/GVy8yCbGf](https://discord.gg/GVy8yCbGf)**

**Before you start**

- Kali Linux VM, amd64 (Intel/AMD) or arm64 (Apple Silicon) both work.
- At least **4 GB RAM** and **15 GB free disk** in the VM. The first build downloads
  a full LaTeX install for PDF export, so it is large.
- Internet access from the VM.
- Plan on **15 to 30 minutes** for the first build. Later starts take seconds.

---

## Part 1: Install Docker and Docker Compose

**ONLY DO PART-1 IF YOU DIDN'T COMPLETE LABS 1 AND 2**

Open a terminal in Kali and run:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose git
sudo systemctl enable docker --now
sudo usermod -aG docker $USER
```

**Log out of Kali and log back in** (or reboot) so your user can run `docker` without `sudo`.

Check that it works:

```bash
docker run --rm hello-world
docker compose version
```

> If `docker compose version` says *"docker: 'compose' is not a docker command"*, your
> Compose install only provides the older command name. Use `docker-compose` (with a
> hyphen) everywhere this guide says `docker compose`.

---

## Part 2: Download and start the app

```bash
cd ~
git clone https://github.com/kkatayama/PenTestReport.git
cd PenTestReport
docker compose up -d --build
```

The build prints a lot of output. When it finishes, check that both containers are up:

```bash
docker compose ps
```

You should see `petereport_django` and `petereport_nginx` running. The Django container
needs another minute or so on first start to set up its database. Watch it with:

```bash
docker compose logs -f petereport
```

When you see a line like `Listening at: http://0.0.0.0:8000`, press `Ctrl+C` to stop
watching (the app keeps running).

---

## Part 3: Open the app in your browser

In Firefox inside Kali, go to:

**https://localhost**

The app uses a **self-signed certificate**, so Firefox shows a *"Warning: Potential
Security Risk Ahead"* page. This is expected. Click **Advanced…** then
**Accept the Risk and Continue**.

Log in with the default administrator account:

| Username | Password    |
|:-------- |:----------- |
| `admin`  | `pentester` |

---

## Part 4: Create your pentester account(s)

Each person on your team gets their own account.

1. In the left menu, open **Configuration → Add User**.
2. Fill in:
   - **Username:** your name or UDel username (for example `jsmith`)
   - **Group:** `administrator` (this lets you create and edit customers, products,
     reports and findings; the `viewer` group is read-only)
   - **Superadmin:** leave unchecked
   - **Email:** your `@udel.edu` address
   - **Password** and **Password confirmation:** choose a password
3. Click **Save User**.
4. Repeat for every pentester (if in a group).

When everyone has an account, log out (top-right) and log back in as **your own
pentester account** for the rest of this guide.

---

## Part 5: Create the customer

1. Open **Customers → Add Customer**.
2. Fill in exactly:

```
Name: Sample Corp
Contact: katayama@udel.edu
Description: Pentest Report for Final Exam
```

3. Click **Save Customer**.

### Delete the default customer

1. Open **Customers → All Customers**.
2. On the row for the default customer named **Customer**, click the red **Delete**
   button, then confirm with **Delete customer**.
3. Only **Sample Corp** should remain.

> Be careful to delete **Customer**, not **Sample Corp**. Deleting a customer also
> deletes every product and report under it.

---

## Part 6: Create the product

1. Open **Products → Add Product**.
2. Fill in:

```
Name: Security Assessment
Customer: Sample Corp
```

(**Product Name** = `Security Assessment`, and pick `Sample Corp` from the
**Customer** dropdown.)

3. Copy and paste each block below into the matching field on the same page.

**Confidentiality**

```
This report and all information contained herein are confidential and proprietary to Sample Corp, INC.
and CPEG-671, LLC. Extreme care should be exercised when handling, referencing, or
distributing this document. CPEG-671 authorizes the mentioned parties to review and disseminate
this document as they see fit in accordance with their data handling policies.
may share this document with auditors under appropriate non-disclosure agreements to
demonstrate compliance with penetration testing requirements.
```

**Legal Disclaimer**

```
All information presented throughout this document is provided as-is and without warranty. Pen-
etration tests and vulnerability assessments are point-in-time analyses. The findings and recom-
mendations reflect conditions observed during the engagement and may not account for changes or
modifications made after the testing period.
```

**Points of Contact**

```
**Sample Corp Contacts:**

| Name           | Title                              | Email              |
|:---------------|:-----------------------------------|:-------------------|
| Teddy Katayama | Chief Information Security Officer | katayama@udel.edu  |

**CPEG 671 Contacts:**

| Name            | Title                            | Email              |
|:----------------|:---------------------------------|:-------------------|
| First Last Name | Primary Pentetration Tester      | YourEmail@udel.edu |
```

> In the **CPEG 671 Contacts** table, replace `First Last Name` and
> `YourEmail@udel.edu` with your own details. If you are in a group, add one row per
> team member (copy the last line and edit it).

4. Click **Save Product**.

---

## Part 7: Create the report

1. Open **Reports → Add Report**.
2. Fill in:

```
Product: Security Assessment
Report Title: Internal Network Pentest
```

(Pick `Security Assessment` from the **Product** dropdown, and type the title in
**Report Title**. Leave **Report ID** as it is; it is filled in for you.)

3. Clear the `TBC` placeholder from **Methodology** and paste:

```
CPEG-671 followed a structured approach combining the NIST SP 800-115 framework and the
Penetration Testing Execution Standard (PTES). This hybrid methodology enabled the team to simulate
modern attacker behavior while ensuring comprehensive coverage of the target systems.

* **Automated Reconnaissance and Scanning:**
  * Used to rapidly identify known vulnerabilities and publicly exposed services.
* **Manual Exploitation and Validation:**
  * Skilled pentesters manually verified the impact of findings, removed false positives, and explored privilege escalation paths.
* **Risk-Based Reporting:**
  * Findings were contextualized based on risk severity and organizational impact to facilitate practical remediation.
```

4. **Report date** is pre-filled with today's date. 
5. Click **Save Report**.

You're set up. You can now add findings to the report, and export it (PDF, HTML,
Markdown and more) from the report's page.

---

## **Part 8: Submit Sample Template Report so I know it is working for you!**

1. Open **Reports → All Reports**
2. Click **View**
3. Click top right **PDF** and select **Template > default**.
4. Submit the generated **PDF** for this assignment

---

## Everyday commands

Run these from inside the `~/PenTestReport` folder.

| What                           | Command                             |
|:------------------------------ |:----------------------------------- |
| Start the app                  | `docker compose up -d`              |
| Stop the app (keeps your data) | `docker compose down`               |
| See if it's running            | `docker compose ps`                 |
| Watch the app's logs           | `docker compose logs -f petereport` |

Your data lives in `~/PenTestReport/app/db.sqlite3`. 
**Do not delete the `PenTestReport` folder** until you have exported your final report. 
You can back it up with:

```bash
cp ~/PenTestReport/app/db.sqlite3 ~/petereport-backup.sqlite3
```

---

## Troubleshooting

**`permission denied while trying to connect to the Docker daemon socket`**
You haven't logged out and back in since running `usermod`. Do that (or reboot). As a
quick fix for the current terminal only, run `newgrp docker`.

**`Cannot connect to the Docker daemon`**
Docker isn't running. Start it with `sudo systemctl start docker`.

**`bind: address already in use` on port 80 or 443**
Another web server in Kali (usually Apache or nginx) is using the port. Stop it, then
start the app again:

```bash
sudo systemctl stop apache2 nginx
docker compose up -d
```

**Browser shows `502 Bad Gateway`**
The Django container is still starting (first start can take a couple of minutes) or it
crashed. Run `docker compose logs -f petereport` and wait for the `Listening at` line.
If it keeps restarting, copy the last error lines and send them to the instructor.

**Build fails with `no space left on device`**
Your VM is out of disk. Free space or grow the VM's disk, then run
`docker system prune -f` and `docker compose up -d --build` again.

**Build fails while downloading packages**
Usually a network hiccup. Run `docker compose up -d --build` again; it picks up where
it left off.

**I forgot my pentester password**
Log in as `admin` / `pentester`, open **Configuration → Users**, and edit your user to
set a new password.

**I deleted the wrong customer / want to start over**
This wipes everything, including all your reports:

```bash
cd ~/PenTestReport
docker compose down
rm app/db.sqlite3
docker compose up -d
```

Then start again from Part 3.
