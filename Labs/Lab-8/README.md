# Lab 8 - CPEG-671 PenTest Report - CUPS Printer Server 2.4.7 (Multiple CVEs)

## CUPS Printer Server Hosted At: [http://10.8.1.14:631/](http://10.8.1.14:631/)

Setting up an exploitable pathway to exploit this printer server without an attached printer was more complicated and just not worth it.
So for this finding, I just want you to report it in context of risk rather than proven exploit.

> Not all findings will exploit a vulnerability.  Some findings will just report on what was discovered / observed and worth noting because of the potential risk that exists if nothing is done.

## Initial Recon

![home.png](../../images/c8f892f9ba08ab6deadc632d24ee5755516218a4.png)

**no printers**

![no-printers.png](../../images/9d5f97da8970f0d7b755a1d91822c9dcb1a1f70a.png)

**no jobs, as there are no printers...**

![no-jobs.png](../../images/6086131188e1eeac4a8ba30df2b357dec3ba708c.png)

## For The Finding

1. In the description, just state something like "during the assessment, we discovered a vulnerable CUPS Printer Server running with no attached printers ...".

   1. CUPS Printer Server v2.4.7 (cups-browsed 2.0.1)

   2. Known Vulnerabilities: CVE-2024-47076, CVE-2024-47175 and CVE-2024-47176

2. Then, add information about what CUPS is and what the concerning vulnerability is.

   1. Feel free to use this exact statement to supplement your description:

      ```asciidoc
      OpenPrinting CUPS (Common Unix Printing System) is an open-source printing system developed for Unix-like operating systems. It allows computers to act as print servers, managing local and network printers efficiently. Cups-Browsed is a daemon that is part of the CUPS system, specifically designed to browse for remote printers shared by other CUPS servers on the network. It facilitates automatic discovery and configuration of network printers, making it easier for users to access and use shared printing resources across a network without manual setup.
      ```

3. For the Impact section, address the vulnerability address the potential risk:

   1. You can use this exact statement:

      ```asciidoc
      In the version 2.0.1 and before of Cups-Browsed, there is an issue from improper handling of the FoomaticRIPCommandLine parameter in PPD (PostScript Printer Description) files. An attacker can exploit this vulnerability by creating a malicious IPP (Internet Printing Protocol) server that sends crafted printer information to a vulnerable Cups-Browsed instance, then execute arbitrary command on the system that vulnerable Cups-Browsed is running.
      ```

4. For the Recommendation, state the obvious:

   1. The CUPS Printer Server is not actually sharing any printers, if you do not plan to share printers using this server then best to remove it as it is known vulnerable to RCE

   2. If you do plan to share printers with this server then ...

## Background Details on Vulnerability

* https://github.com/OpenPrinting/cups-browsed/security/advisories/GHSA-rj88-6mr5-rcw8

* https://cve.pentestfactory.de/?cve=CVE-2024-47176

* https://ubuntu.com/blog/cups-remote-code-execution-vulnerability-fix-available

* https://www.evilsocket.net/2024/09/26/Attacking-UNIX-systems-via-CUPS-Part-I/
