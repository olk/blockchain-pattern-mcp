---
title: OpenTimestamps
id: opentimestamps
tags:
- timestamping
created: '2026-10-24T09:55:12.997203Z'
source: https://opentimestamps.org/
source_domain: opentimestamps.org
fetched_at: '2026-10-24T09:55:12.996508Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

OpenTimestamps
A timestamping proof standard
OpenTimestamps aims to be a standard format
        for blockchain timestamping.
Stamp & Verify
Use the in-browser
          stamper and verifier
How it works
Details on
          OpenTimestamps
Members
Companies using
          OpenTimestamps
Code repositories
OpenTimestamps
          repositories
Mailing lists
OpenTimestamps
          announcements
Stamp & Verify
Drop here a file to
stamp
OR
an
.ots
proof file to
verify
Drop here the stamped file
The hash is calculated on your browser preserving your privacy.
More
...
Timestamping proof download will start automatically after uploading document.
52%
Hashing
Timestamp of
Document digest (
):
Bitcoin Attestation
Unknown Attestation
Pending/Other Attestation
Comments
Fork
Copied to Clipboard:
How it Works
A timestamp proves that some data existed prior to some point in time. OpenTimestamps defines a set of
        operations for creating provable timestamps and later independently verifying them.
        At the time of writing timestamping on the Bitcoin blockchain is supported, the format is flexible enough to
        support a variety of methods.
More.
Anyone could realize a timestamp with the permissionless blockchain by paying the transaction fees, for your
        convenience we offer
calendar servers
that perform this operation for you. These
        servers are
free to use
and they don't require any registration or api key.
Python
Javascript
Java
```
$ pip3 install opentimestamps-client
$ ots stamp my-file

          
```
More
```
$ npm install -g opentimestamps
$ ots-cli.js stamp my-file

          
```
More
```
$ git clone https://github.com/opentimestamps/java-opentimestamps
$ cd java-opentimestamps
$ mvn install
$ java -jar target/OtsCli.jar stamp my-file

          
```
More
Calendars
The following are the,
free to use
, default calendars used
        by OpenTimestamps. They rely on donations to reduce maintainers efforts, they accept bitcoin and some accept
        lightning network payments. Check the calendars
uptime
.
Alice
Bob
Finney
Catallaxy
Members
Eternity wall
Stampery
Block Notary
Verisart
Signatura
PROOF YOURSELF
TRUSTHUB
PROXAE
catallaxy
Bylls
XcooBee
CondominioAdvisor
Cerved
TramitApp
Ayi & asociados
Tutelio
Id shooter
Creativity Safe
Jenia Software
Certifirm
DGI
Intesi Group
Trusty
Stampiz
Fakeproof
Certika
Knowmad Institut
Savis Digital
Simpleproof
Digital Timestamps
Zoho
BTCfactura
Add your company here
Repositories
Client
Client tool to perform stamping of files through a
          calendar server and to verify OpenTimestamps proof
opentimestamps-client
Server
Calendar Server receiving timestamp request from
          clients
opentimestamps-server
Python
Common library
python-opentimestamps
Javascript
Common library & Client tool
javascript-opentimestamps
Java
Common library & Client tool
java-opentimestamps
Rust
Rust library
rust-opentimestamps