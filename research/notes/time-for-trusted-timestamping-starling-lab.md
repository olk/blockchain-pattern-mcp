---
title: Time for Trusted Timestamping – Starling Lab
id: time-for-trusted-timestamping-starling-lab
tags:
- timestamping
created: '2026-10-24T09:55:14.651474Z'
source: https://www.starlinglab.org/news-and-events/time-for-trusted-timestamping/
source_domain: www.starlinglab.org
fetched_at: '2026-10-24T09:55:14.650586Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

Time for Trusted Timestamping – Starling Lab
Jun 3, 2024
Time for Trusted Timestamping
Most of Starling Lab’s work involves
trusted timestamping
. Normally timestamping is very easy: you simply add  a timestamp field to your metadata and call a function such as
`time.Now()`
. Trusted timestamping, by contrast, is concerned with proving that the provided timestamp is actually correct, and wasn’t forged after the fact.
This is simple to do in one direction, in order to prove some data existed
after
a certain point in time. That can be easily achieved by including unguessable current information, such as news headlines and stock prices. A
classic
pop culture example is kidnappers proving a hostage is still alive by having them pose with that day’s newspaper.
But trusted timestamping is concerned with the opposite direction: proving data existed
before
a certain time. This is not so easily done, but it is possible, and the use cases are quite important.
Purpose
There are three main reasons for doing trusted timestamping.
Verifying old cryptographic signatures
Data integrity
Proof of technology ✨
In addition to these there is the obvious one: authenticity. Trusted timestamping can prove that a document that claims to have been made on a certain date was actually created on that date.
Verifying Signatures
The mainstream industry use case is verifying that a signature was added on a given date. For example, Apple
requires
timestamping as part of its code-signing process. The reasoning is simple: sometimes private keys get leaked or revoked. This scenario can break the guarantees signatures provide, namely that you can be sure of the author of the signed data.
Once a key is leaked, can we validate any previous signatures? They could have been made by a third party using the leaked key. But if the signature was timestamped, we can know whether the signature was created before the key was made invalid. This is a
real problem
that trusted timestamping solves.
Data Integrity
A basic method of ensuring data integrity is storing hashes. But what if those hashes are tampered with? Using signatures instead allows us to verify that no one but a person/org we trust has modified the data. But what if we don’t want to trust that person, or their ability to guard their keys? Using signatures adds an extra moving part and security risk that in some cases may not even be needed. If we can agree that the data was valid and unmodified at a certain point in time, trusted timestamping will provide data integrity forever. An example use case is backups, or storing org-internal archival data like legal agreements.
Proof of Technology
This is a new, modern use case. As AI-generated content gets better and better, being able to prove that a piece of media was generated before certain AI software even existed will become extremely important. Trusted timestamping has the ability to end all these new uncomfortable arguments that such-and-such picture was created whole-cloth by some inscrutable algorithm, and instead bring us back into old school discussions about whether something looks “PhotoShopped”.
Of course, it can be that AI content generation has advanced too far for trusted timestamping to be useful. But the technology is not perfect, nor has it peaked. As the saying goes, the best time to
plant a tree
timestamp data was 20 years ago, the second best time is now.
Software
There currently exist two viable trusted timestamping methods I am aware of. The first is
OpenTimestamps
, and the second is the Time-Stamp Protocol, or
RFC 3161
. The former timestamps using Bitcoin (but efficiently, not one timestamp per block) and the latter uses the signature of a trusted service (Time Stamp Authority).
Here is a quick comparison:
You can learn more about OpenTimestamps on the website. Beyond the actual RFC linked above, you can learn more about RFC 3161 by playing around with
OpenSSL
,
use the CLI
and type the command
`man openssl-ts`
I’m not going to dive any deeper into these tools than the above table, but my general recommendation is to use RFC 3161 with a good third-party unless not needing to trust anyone is actually a requirement for your project. And you could always do both!
Usage
OpenTimestamps has a CLI tool and libraries in several programming languages, see
here
. It also has a GUI
on the website
.
RFC 3161 is supported by OpenSSL as a CLI tool with the openssl ts command. To make RFC 3161 timestamping on the CLI easier (as it’s not just one OpenSSL command), I’ve created a bash script each for timestamping and verifying. You can get them
here
.
The only GUI option for RFC 3161 I’m aware of is on the
freeTSA.org
website, although personally I have no reason to trust freeTSA. Better than nothing though, for anyone who doesn’t use the command line.
For trusted third-parties there are
various
options, including reputable companies such as
DigiCert
.
Conclusion
It’s time for trusted timestamping! The cost of this is basically zero (storing a few kilobytes of proof at most), but the advantage can be very large. It’s one of those things that you’ll wish you had done at the start.
Many groups can act on this by adding timestamps for their documents and media. In increasing order of importance:
General public
: timestamp your important documents and media to prove their authenticity. You can do this today on your phone with
ProofMode
, and on the desktop using CLI or GUI tools as discussed above.
Archivists
: timestamp everything you archive, for integrity and authenticity. For redundancy consider using both methods mentioned above and
many
RFC 3161 timestamp authorities.
Developers
: if you work on software where data or signature integrity is at all important, add trusted timestamping to your application. And if you use Git signing, you can easily start timestamping all those signatures, see
here
.