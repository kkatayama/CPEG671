# Lab 2 - Reversing Network Protocols

## Your Task:

You've been brought in as an outside incident responder. A client is concerned that a bad actor is living inside their network and quietly exfiltrating company secrets. Their internal incident response (IR) team has narrowed the suspicious activity down to a single host and captured two short windows of its network traffic: `net1.pcap` and `net2.pcap`.

The IR team shared one more detail: while they were investigating, they believe the threat actor caught on that his activity was being monitored. He then changed his exfiltration technique to hide what was being delivered in the payload. That second, more careful attempt is the one recorded in `net2.pcap`.

Your job is to review both captures, collect the evidence, recover what was stolen, and then explain what happened in plain language that the client's executives can understand.

## Objective

The objective of this lab is to use network forensic tools to uncover secrets transmitted over the network.  Students will use WireShark that comes pre-packaged with Kali as well as the open-source NetworkMiner to examine the same `pcap` file in different ways. 

> These packet capture files were originally part of CTF challenges I submitted at 2025 Secure Delaware CTF

## Lab Steps

**1. Download both `net1.pcap` and `net2.pcap` files and transfer them to your Kali-VM:**

```bash
scp net*.pcap teddy@172.16.163.128:/home/teddy/
```

**2. In your Kali-VM, open WireShark:**

> `Applications > 09 - Discovery >  Network Sniffing > wireshark` 



:hacker: 

**3. Open the first `net1.pcap` file:**

#### update system and all packges:

```bash
sudo apt update && sudo apt upgrade -y
```

##### install `podman`

```bash
sudo apt install podman -y
```

##### run ntopng

```bash

```

```bash
sudo apt update && sudo apt install -y docker.io
```

```bash
sudo systemctl enable --now docker
```

```bash
sudo usermod -aG docker $USER
```

```bash
newgrp docker
```

```bash
sudo apt install apt-transport-https ca-certificates curl gnupg lsb-release
```

Paste the following exact configuration lines right between the top comments:

```bash
curl -fsSL https://download.docker.com/linux/debian/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
```

```bash
echo \
"deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/debian \
$(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

```bash

```
