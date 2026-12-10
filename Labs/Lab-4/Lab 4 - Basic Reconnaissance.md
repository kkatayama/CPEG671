# Lab 4 - CPEG-671 PenTest Report: Host Reconnaissance (Scope)

**CPEG 471/671** · Identify reachable lab services, verify what Nmap finds, and document the results in your report.

## 1. Scan the lab subnet

Connect to the course VPN inside your Kali VM. 
Run this from your Lab 4 working directory:

```bash
sudo nmap -sV --open --dns-servers 10.8.0.1 -p 80,631,3306,5678,7860,8080,9000,9001 -oA recon 10.8.1.0/27
```

Read the results in the terminal or open `recon.nmap`. Nmap also saves `recon.xml` for the HTML reports and `recon.gnmap` as a compact text export. Your results cover the listed TCP ports on hosts that Nmap discovers. A host missing from the report may still be online.

## 2. Generate and compare the HTML reports

If `xsltproc` is missing, install it with `sudo apt install xsltproc`. Download both stylesheets:

```bash
mkdir -p "$HOME/bin"
wget --content-disposition -P "$HOME/bin" 'https://raw.githubusercontent.com/Haxxnet/nmap-bootstrap-xsl/main/nmap-bootstrap.xsl'
wget --content-disposition -P "$HOME/bin" 'https://github.com/dreizehnutters/NmapView/releases/download/v3.4a/NmapView.xsl'
```

From the directory containing `recon.xml`, run:

```bash
xsltproc -o recon-view.html ~/bin/NmapView.xsl recon.xml
xsltproc -o recon-bootstrap.html ~/bin/nmap-bootstrap.xsl recon.xml
```

Open both HTML files in your browser and find their **Open Services** tables.

- **NmapView** (`recon-view.html`) shows summary statistics and lets you hide columns interactively. Try hiding **CPE** and restoring it. This view works well for exploring small to medium inventories.
- **nmap-bootstrap** (`recon-bootstrap.html`) uses a simpler layout with fewer graphs. Try searching the services table by hostname or port. This view is handy for reading through medium to large inventories.

Both reports use the same XML, so the layout can differ while the underlying scan evidence stays the same. [nmap-bootstrap project](https://github.com/Haxxnet/nmap-bootstrap-xsl) · [NmapView v3.4a](https://github.com/dreizehnutters/NmapView/releases/tag/v3.4a)

## 3. Verify the services and update your report

Open **Reports → All Reports**, click **Edit** for your report, and add the following to **Scope**:

1. **In scope.** Describe Sample Corp’s `10.8.1.0/27` subnet, the listed TCP ports, and the permitted browser checks of discovered web services.
2. **Out of scope.** State that all other networks are excluded, including campus, office, home, public internet, and other VPN networks.
3. **Host and service inventory.** Add one row for every open TCP port observed. If a host has two open ports, give it two rows.

For discovered web services, open the IP and port in your browser. For example, try [Apache](http://10.8.1.10:80/), [Langflow](http://10.8.1.11:7860/), or [phpMyAdmin](http://10.8.1.12/), if they appeared in your results. Look for the application name and version on its landing page, footer, or About page. Where the application and server differ, record both and label which version or CPE belongs to which component. For example, an Apache CPE from a scan of phpMyAdmin describes the web server. If a version or CPE is unavailable, write **Not verified**. Use plain-text CPEs and briefly note where you found any details you added.

```
| Hostname            | Address   | Port | Protocol | Service  | Product      | Version | CPE                                                                                                     |
|:--------------------|:----------|:-----|:---------|:-------- |:-------------|:--------|:--------------------------------------------------------------------------------------------------------|
| apache.cpeg.lab     | 10.8.1.10 | 80   | tcp      | http     | Apache httpd | 2.4.49  | [cpe:/a:apache:http_server:2.4.49](https://cve.pentestfactory.de/?cpe=cpe:/a:apache:http_server:2.4.49) |
| langflow.cpeg.lab   | 10.8.1.11 | 7860 | tcp      | http     | Langflow AI  | 1.8.1   | [cpe:/a:langflow:langflow:1.8.1](https://cve.pentestfactory.de/?cpe=cpe:2.3:a:langflow:langflow:1.8.1)  |
| phpmyadmin.cpeg.lab | 10.8.1.12 | 80   | tcp      | http     | phpMyAdmin   | 4.8.1   | [cpe:/a:apache:http_server:2.4.25](https://cve.pentestfactory.de/?cpe=cpe:/a:apache:http_server:2.4.25) |
```

After you finish adding scope, click the green save button ![](../../images/4c9e72e10310160b48225193034a2b88a625b6f4.png) below to save your changes.
