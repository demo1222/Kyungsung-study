# Team Presentations: Practice Questions

Computer Security · Final Exam · the 6 team presentations

> **Scope note**
>
> The professor's *Final Exam Guide* already covers all 6 teams: Wireshark (Q75–79), Aircrack-ng (Q80–84), CyberChef (Q85–86), Ghidra (Q87–91), OWASP Dependency-Check (Q92–96) and Deepfakes (Q97–101). Learn those 27 answers first: they are the professor's own wording. This set goes further. Every question comes from the teams' slides and speaker notes, so you are ready if the exam asks about details the guide leaves out.

How to use it: do Part A (multiple choice) and Part B (written questions) without looking. Answers are in Part C (multiple choice) and Part D (model answers for the written questions).

## Part A: Multiple-Choice Questions

### Team 1: Wireshark

**A1.** What kind of tool is Wireshark?  
a) A free, open-source network protocol analyzer &nbsp;&nbsp; b) A reverse-engineering framework &nbsp;&nbsp; c) A password-cracking suite &nbsp;&nbsp; d) A vulnerability scanner

**A2.** The team described the Wireshark workflow as four steps. Which order is correct?  
a) Capture → Filter → Inspect → Explain &nbsp;&nbsp; b) Filter → Capture → Explain → Inspect &nbsp;&nbsp; c) Capture → Inspect → Encrypt → Report &nbsp;&nbsp; d) Inspect → Capture → Filter → Explain

**A3.** Which component lets Wireshark capture packets on Windows?  
a) OpenSSL &nbsp;&nbsp; b) WinRAR &nbsp;&nbsp; c) USBPcap &nbsp;&nbsp; d) Npcap

**A4.** What does a display filter do?  
a) Encrypts the capture file &nbsp;&nbsp; b) Deletes packets that do not match &nbsp;&nbsp; c) Narrows what is shown without deleting the captured packets &nbsp;&nbsp; d) Blocks traffic on the network

**A5.** What is the order of the TCP three-way handshake?  
a) SYN → SYN-ACK → ACK &nbsp;&nbsp; b) SYN-ACK → SYN → ACK &nbsp;&nbsp; c) ACK → SYN → SYN-ACK &nbsp;&nbsp; d) SYN → ACK → SYN-ACK

**A6.** In the DNS demo (`nslookup example.com`), what did an **AAAA** record return?  
a) An IPv6 address &nbsp;&nbsp; b) A MAC address &nbsp;&nbsp; c) A mail server &nbsp;&nbsp; d) An IPv4 address

**A7.** Which protocol did the `ping 8.8.8.8` demo use, with Echo Request and Echo Reply messages?  
a) UDP &nbsp;&nbsp; b) ICMP &nbsp;&nbsp; c) TCP &nbsp;&nbsp; d) DNS

**A8.** Which port does HTTPS commonly use?  
a) 22 &nbsp;&nbsp; b) 443 &nbsp;&nbsp; c) 53 &nbsp;&nbsp; d) 80

**A9.** In which file format did the team save the capture so it could be reopened later?  
a) .pcapng &nbsp;&nbsp; b) .json &nbsp;&nbsp; c) .cap &nbsp;&nbsp; d) .pptx

**A10.** Which statement about HTTPS traffic in a normal Wireshark capture is correct?  
a) TLS encrypts the application data, so the content is not readable &nbsp;&nbsp; b) HTTPS uses UDP port 53 &nbsp;&nbsp; c) HTTPS cannot be captured at all &nbsp;&nbsp; d) Wireshark shows the readable page content

### Team 2: Aircrack-ng

**A11.** Aircrack-ng is best described as:  
a) A network protocol analyzer for wired Ethernet &nbsp;&nbsp; b) A commercial antivirus &nbsp;&nbsp; c) A single GUI program for Windows &nbsp;&nbsp; d) A free, open-source suite of command-line tools for assessing 802.11 (Wi-Fi) security

**A12.** Which tool in the suite switches a Wi-Fi card into **monitor mode**?  
a) airodump-ng &nbsp;&nbsp; b) aireplay-ng &nbsp;&nbsp; c) airdecap-ng &nbsp;&nbsp; d) airmon-ng

**A13.** Which tool **captures 802.11 frames** and lists nearby networks?  
a) airbase-ng &nbsp;&nbsp; b) airodump-ng &nbsp;&nbsp; c) airmon-ng &nbsp;&nbsp; d) aircrack-ng

**A14.** In the demo, why did the team send **deauthentication** frames with aireplay-ng?  
a) To decrypt the traffic &nbsp;&nbsp; b) To force the client to reconnect so the WPA handshake could be captured &nbsp;&nbsp; c) To switch the card into monitor mode &nbsp;&nbsp; d) To crash the router

**A15.** What did aircrack-ng compare against the captured handshake?  
a) A wordlist of candidate passphrases &nbsp;&nbsp; b) The client's MAC address &nbsp;&nbsp; c) The router's firmware &nbsp;&nbsp; d) The Wi-Fi channel list

**A16.** Which Wi-Fi protocol uses RC4 with short, reused initialization vectors and is "broken: never use"?  
a) WPA2-Enterprise &nbsp;&nbsp; b) WPA3 &nbsp;&nbsp; c) WPA2 &nbsp;&nbsp; d) WEP

**A17.** What is WPA2's main weak point, according to the team?  
a) Its AES cipher is broken &nbsp;&nbsp; b) It cannot be used with routers &nbsp;&nbsp; c) Anyone who records a login can guess the password offline &nbsp;&nbsp; d) It has no encryption

**A18.** What does WPA3's **SAE ("Dragonfly")** handshake block?  
a) Monitor mode &nbsp;&nbsp; b) Firmware updates &nbsp;&nbsp; c) Offline password guessing &nbsp;&nbsp; d) All Wi-Fi traffic

**A19.** Which 2017 flaw in WPA2's handshake was patched by vendors?  
a) Heartbleed &nbsp;&nbsp; b) Spectre &nbsp;&nbsp; c) FMS &nbsp;&nbsp; d) KRACK

**A20.** Which defense stops forced disconnects (deauth attacks)?  
a) Turning on WPS &nbsp;&nbsp; b) Using WEP &nbsp;&nbsp; c) Hiding the network name &nbsp;&nbsp; d) Requiring PMF (Protected Management Frames)

### Team 3: CyberChef

**A21.** Who developed CyberChef?  
a) GCHQ (UK Government Communications Headquarters) &nbsp;&nbsp; b) OWASP &nbsp;&nbsp; c) The NSA &nbsp;&nbsp; d) NIST

**A22.** About how many built-in operations does CyberChef have?  
a) 60+ &nbsp;&nbsp; b) 6,000+ &nbsp;&nbsp; c) 600+ &nbsp;&nbsp; d) 12

**A23.** What is **Base64**?  
a) An encryption algorithm with a secret key &nbsp;&nbsp; b) A hash function &nbsp;&nbsp; c) A base-16 number system &nbsp;&nbsp; d) A method of encoding binary data into text using 64 characters

**A24.** **Hexadecimal** is:  
a) A base-2 system &nbsp;&nbsp; b) A base-64 encoding &nbsp;&nbsp; c) A base-16 system using 0–9 and A–F &nbsp;&nbsp; d) A substitution cipher

**A25.** ROT13 shifts each letter by:  
a) 26 positions &nbsp;&nbsp; b) a different amount for each letter &nbsp;&nbsp; c) 3 positions &nbsp;&nbsp; d) 13 positions

**A26.** What does URL (percent) decoding turn `%20` into?  
a) A newline &nbsp;&nbsp; b) A percent sign &nbsp;&nbsp; c) A slash &nbsp;&nbsp; d) A space

**A27.** How is the **Vigenère cipher** different from the Caesar shift?  
a) It only works on numbers &nbsp;&nbsp; b) It always shifts by 13 &nbsp;&nbsp; c) It uses no key &nbsp;&nbsp; d) It uses a secret keyword, so letters are shifted by different amounts

**A28.** In the EXIF challenge, which piece of metadata created a privacy risk?  
a) The file size &nbsp;&nbsp; b) The colour space &nbsp;&nbsp; c) The ISO value &nbsp;&nbsp; d) GPS latitude and longitude

**A29.** Which statement about encoding (Base64, Hex) versus encryption (Vigenère) is correct?  
a) Encoding can be reversed by anyone with the matching decoding operation; encryption needs the key &nbsp;&nbsp; b) Neither can be reversed &nbsp;&nbsp; c) Both need a secret key &nbsp;&nbsp; d) Encoding is stronger than encryption

### Team 4: Ghidra

**A30.** Who released Ghidra to the public, and when?  
a) The U.S. NSA, March 5, 2019 &nbsp;&nbsp; b) GCHQ, 2016 &nbsp;&nbsp; c) OWASP, 2021 &nbsp;&nbsp; d) Microsoft, 2010

**A31.** What does a **disassembler** do?  
a) Compiles source code &nbsp;&nbsp; b) Produces C-like pseudocode &nbsp;&nbsp; c) Encrypts binaries &nbsp;&nbsp; d) Translates machine instructions into assembly

**A32.** What does a **decompiler** do?  
a) Runs the program in a sandbox &nbsp;&nbsp; b) Detects viruses automatically &nbsp;&nbsp; c) Deletes unused functions &nbsp;&nbsp; d) Shows a C-like view of program logic

**A33.** Which Ghidra feature shows where a function, string or address is used?  
a) Cross-references &nbsp;&nbsp; b) Scripting &nbsp;&nbsp; c) Symbol tree &nbsp;&nbsp; d) Function graph

**A34.** Which file did the team analyze in their lab?  
a) A Java .jar file &nbsp;&nbsp; b) A Linux kernel image &nbsp;&nbsp; c) A native ARM64 library (`libimage_processing_util_jni.so`) from an Android APK &nbsp;&nbsp; d) A Windows .exe game

**A35.** What file format and architecture did Ghidra report for that library?  
a) Mach-O, PowerPC &nbsp;&nbsp; b) ELF shared library, 64-bit little-endian AArch64 (ARM64) &nbsp;&nbsp; c) ELF, 16-bit MIPS &nbsp;&nbsp; d) PE file, 32-bit x86

**A36.** Which is a **limitation** of Ghidra, according to the team?  
a) It is expensive &nbsp;&nbsp; b) It cannot open EXE files &nbsp;&nbsp; c) Obfuscation and packing can make analysis harder &nbsp;&nbsp; d) It supports only one processor

**A37.** Which similar tool is "powerful, but advanced capabilities may require a paid license"?  
a) IDA &nbsp;&nbsp; b) Ghidra &nbsp;&nbsp; c) radare2 &nbsp;&nbsp; d) Cutter

### Team 5: OWASP Dependency-Check

**A38.** Dependency-Check is a tool for:  
a) Penetration testing a running web server &nbsp;&nbsp; b) Packet capture &nbsp;&nbsp; c) Software Composition Analysis (SCA): finding known vulnerabilities in project dependencies &nbsp;&nbsp; d) Wi-Fi auditing

**A39.** What is **OWASP WebGoat**?  
a) A vulnerability database &nbsp;&nbsp; b) A firewall &nbsp;&nbsp; c) A deliberately vulnerable training application for learning web security &nbsp;&nbsp; d) A Linux distribution

**A40.** Which organization maintains the **NVD** (National Vulnerability Database)?  
a) GCHQ &nbsp;&nbsp; b) NSA &nbsp;&nbsp; c) OWASP &nbsp;&nbsp; d) NIST

**A41.** Match the terms: CVE, CVSS, CPE.  
a) CVE = vendor, CVSS = patch, CPE = exploit &nbsp;&nbsp; b) CVE = severity score, CVSS = product name, CPE = vulnerability ID &nbsp;&nbsp; c) CVE = individual vulnerability record, CVSS = severity scoring, CPE = affected product/version description &nbsp;&nbsp; d) All three are scanners

**A42.** What does the `--noupdate` option do?  
a) Deletes the cache &nbsp;&nbsp; b) Skips the database update and uses locally cached data &nbsp;&nbsp; c) Updates the NVD data only &nbsp;&nbsp; d) Stops the report being written

**A43.** How many vulnerable dependencies did the WebGoat report list?  
a) 9 &nbsp;&nbsp; b) 97 &nbsp;&nbsp; c) 0 &nbsp;&nbsp; d) 45

**A44.** Which CVSS range is **HIGH**?  
a) 7.0–8.9 &nbsp;&nbsp; b) 9.0–10.0 &nbsp;&nbsp; c) 0.1–3.9 &nbsp;&nbsp; d) 4.0–6.9

**A45.** CVE-2016-7103 (jQuery UI XSS) had a CVSS v3 score of 6.1. What is its severity?  
a) Medium &nbsp;&nbsp; b) Low &nbsp;&nbsp; c) Critical &nbsp;&nbsp; d) High

**A46.** Why should the NVD API key be kept private?  
a) It is the WebGoat admin password &nbsp;&nbsp; b) It is not secret &nbsp;&nbsp; c) It decrypts the report &nbsp;&nbsp; d) It authorizes API requests to NVD; it should not go into public reports or source control

### Team 6: Deepfakes

**A47.** Which tool did the deepfake team demonstrate?  
a) Deep-Live-Cam &nbsp;&nbsp; b) DeepFaceLab &nbsp;&nbsp; c) Photoshop &nbsp;&nbsp; d) FaceApp

**A48.** Which two AI models did the team download for Deep-Live-Cam?  
a) VGG16 and MobileNet &nbsp;&nbsp; b) GPT and BERT &nbsp;&nbsp; c) inswapper_128_fp16.onnx and gfpgan-1024.onnx &nbsp;&nbsp; d) yolo and resnet

**A49.** What score did F-Secure give the team's webcam output?  
a) 100/100 &nbsp;&nbsp; b) 50/100 &nbsp;&nbsp; c) 9/100 &nbsp;&nbsp; d) 91/100

**A50.** Which is **not** one of the common deepfake types the team listed?  
a) Voice cloning &nbsp;&nbsp; b) SQL injection &nbsp;&nbsp; c) Face swapping &nbsp;&nbsp; d) Facial reenactment

**A51.** Which statement about deepfake detection is correct, according to the team?  
a) Detectors never produce false positives &nbsp;&nbsp; b) No detector is 100% reliable &nbsp;&nbsp; c) Datasets are always complete &nbsp;&nbsp; d) Deep-Live-Cam can detect deepfakes

## Part B: Written Questions

### Team 1: Wireshark

**B1.** What is Wireshark, and what are the three main reasons people use it?

**B2.** Name the four layers Wireshark shows when a packet is decoded, and say what information each one carries.

**B3.** Explain the TCP three-way handshake. How does UDP differ from TCP?

**B4.** What is the difference between a capture and a display filter? Give two example filters from the presentation.

**B5.** Why does Wireshark use require permission, and what are its limits for encrypted traffic?

### Team 2: Aircrack-ng

**B6.** Name the six programs in the Aircrack-ng suite and say what each one does.

**B7.** Describe the steps of the live demo, from finding the adapter to "KEY FOUND".

**B8.** Compare WEP, WPA2 and WPA3: encryption, weak point and verdict.

**B9.** "Encryption is only as strong as the password behind it." Explain this using the team's numbers.

**B10.** What are the four phases of a professional Wi-Fi audit, and which two separate an audit from a crime?

**B11.** List the six settings the team recommended for securing your own Wi-Fi.

### Team 3: CyberChef

**B12.** What is CyberChef, and what makes it special?

**B13.** Explain the difference between encoding (Base64, Hex, URL encoding, binary) and encryption (Caesar, Vigenère).

**B14.** What is EXIF metadata, and why was the EXIF challenge a security lesson?

**B15.** The team's closing question: "If you receive a piece of encoded or hidden data, how would you find out what it contains?" Answer it.

### Team 4: Ghidra

**B16.** What is reverse engineering? Give the four-step workflow and three uses.

**B17.** Explain the difference between disassembling and decompiling. Does Ghidra recover the original source code?

**B18.** Describe the team's lab: what they analyzed, what workflow they followed, and what they found.

**B19.** Give Ghidra's main strengths and limitations, and compare it with one similar tool.

### Team 5: OWASP Dependency-Check

**B20.** Why do software dependencies matter for security? What three questions does SCA answer?

**B21.** Explain how Dependency-Check works, from the NVD data to the report.

**B22.** Explain each part of this command: `dependency-check.bat --project "WebGoat" --scan "C:\...\WebGoat-main" --out "C:\reports" --format HTML --noupdate`

**B23.** Summarize the WebGoat findings and explain why a CVE match is not proof that a system can be exploited.

### Team 6: Deepfakes

**B24.** What are deepfakes, how are they made, and what are the four common types?

**B25.** Why are deepfakes a cybersecurity threat? Give the four threat categories with examples.

**B26.** Explain Deep-Live-Cam's four-step face-swapping process and the team's detection test.

**B27.** What prevention and ethical measures did the team recommend? How should you verify a suspicious request in a video call?

## Part C: Multiple-Choice Answers

| Q | Ans | Why |
|---|---|---|
| A1 | a | "A free and open-source network protocol analyzer" |
| A2 | a | Capture → Filter → Inspect → Explain (the team's takeaway slide) |
| A3 | d | Npcap supports packet capture on Windows; USBPcap was optional and not needed |
| A4 | c | Filters narrow the view; the captured packets stay |
| A5 | a | Client SYN → server SYN-ACK → client ACK |
| A6 | a | A = IPv4, AAAA = IPv6 |
| A7 | b | ICMP carries diagnostic messages; it is not a transport protocol |
| A8 | b | TCP 443 (the team used `curl` to generate HTTPS traffic) |
| A9 | a | Saved as `Wireshark_Practical_Demo.pcapng` |
| A10 | a | TLS encrypts the application data |
| A11 | d | Command-line suite for 802.11; first released 2006, written in C, GPL v2 |
| A12 | d | `airmon-ng start wlo1` → interface `wlo1mon` |
| A13 | b | `airodump-ng wlo1mon` lists networks, channel, encryption, signal |
| A14 | b | The client reconnects and redoes the WPA handshake, which is captured |
| A15 | a | `aircrack-ng -w wordlist.txt -b <BSSID> handshake-09.cap` |
| A16 | d | WEP (1997): keys recovered from traffic in minutes |
| A17 | c | AES-CCMP is strong; the password can be guessed offline with no rate limit |
| A18 | c | SAE blocks offline guessing; "transition mode" can still be downgraded |
| A19 | d | KRACK (2017) |
| A20 | d | PMF (802.11w) blocks forced disconnects |
| A21 | a | GCHQ |
| A22 | c | 600+ operations, runs in the browser, drag and drop |
| A23 | d | Binary data → text using 64 characters |
| A24 | c | Base-16 |
| A25 | d | 13 positions |
| A26 | d | `%20` → space |
| A27 | d | A keyword gives multiple shifts; Caesar uses one fixed shift |
| A28 | d | GPS location (51°30'N, 0°7'W) of a "do not publish" holiday photo |
| A29 | a | Encoding is not protection; anyone can decode it |
| A30 | a | NSA, March 5 2019; full source code April 4 2019 |
| A31 | d | Machine code → assembly |
| A32 | d | C-like pseudocode |
| A33 | a | Cross-references |
| A34 | c | `lib/arm64-v8a/libimage_processing_util_jni.so` |
| A35 | b | ELF shared library, 64-bit, little-endian, AArch64 |
| A36 | c | Also: needs practice, decompiler output can mislead, does not prove safe or malicious |
| A37 | a | IDA / IDA Free |
| A38 | c | SCA |
| A39 | c | OWASP's intentionally vulnerable training app |
| A40 | d | NIST |
| A41 | c | CVE = record, CVSS = score, CPE = product/version |
| A42 | b | Uses local cache, so refresh the data separately |
| A43 | a | 97 scanned (94 unique), **9 vulnerable**, 45 vulnerabilities, 0 suppressed |
| A44 | a | 7.0–8.9 |
| A45 | a | 4.0–6.9 = Medium |
| A46 | d | Keep it out of reports and source control |
| A47 | a | Deep-Live-Cam (open source, real-time webcam face swap) |
| A48 | c | inswapper_128_fp16.onnx + gfpgan-1024.onnx, stored in the models folder |
| A49 | d | 91/100, classified as a deepfake |
| A50 | b | The four types: face swapping, voice cloning, facial reenactment, AI-generated videos |
| A51 | b | Also: attackers adapt, datasets can be biased, false positives hurt trust |

## Part D: Model Answers for the Written Questions

### Team 1: Wireshark

**B1.** Wireshark is a **free, open-source network protocol analyzer**: it captures packets and shows their details in a readable form, packet by packet. People use it for (1) **troubleshooting**: failed connections, delays, retransmissions, DNS problems; (2) **learning**: watching TCP, UDP, DNS and ICMP work; (3) **security analysis**: investigating unusual destinations, ports or repeated connection attempts. The team's motto: *"Wireshark provides visibility. Human analysis provides meaning."*

**B2.**

| Layer | Example protocol | Information |
|---|---|---|
| Link | Ethernet II | Source and destination **MAC addresses** (local network) |
| Network | IPv4 | Source and destination **IP addresses** |
| Transport | TCP or UDP | **Ports**, sequence numbers, flags |
| Application | DNS, TLS, HTTP | What the application is doing (a query, encrypted data, ...) |

In the ICMP example, Ethernet II showed MACs, IPv4 showed IPs, and ICMP showed the echo type, sequence number and checksum.

**B3.** TCP is **connection-oriented and reliable**: before data is sent, the client sends **SYN** (request a connection), the server answers **SYN-ACK**, and the client confirms with **ACK**. Acknowledgements and retransmission make delivery reliable; sequence numbers make it ordered. **UDP is connectionless**: it sends datagrams without a handshake, has lower overhead, and suits time-sensitive traffic. DNS, DHCP and QUIC may use UDP. DNS commonly uses UDP port 53, and TCP in some cases.

**B4.** The **capture** collects every packet on the chosen interface during the session. A **display filter** only changes what is **shown**: it does not delete the rest of the capture. Examples: `tcp`, `udp`, `dns`, `icmp`, `tcp.flags.syn == 1` (SYN packets) and `dns.qry.name == "example.com"`.

**B5.** Captures can contain **personal or confidential information**, so: capture only your own traffic or networks you are **authorized** to monitor, store and share captures carefully, and share only the evidence needed. Limits: Wireshark shows only traffic that reaches the chosen interface, not every packet on every network, and **HTTPS/TLS encrypts the application data**, so it cannot show protected page content. A single packet also does not prove an attack happened: you need context and patterns.

### Team 2: Aircrack-ng

**B6.**

| Program | Job |
|---|---|
| airmon-ng | Switches a Wi-Fi card into **monitor mode** |
| airodump-ng | **Captures** 802.11 frames and lists nearby networks |
| aireplay-ng | **Injects** frames (for example deauth) to test how a network reacts |
| aircrack-ng | **Tests** WEP keys and WPA/WPA2 passphrase strength |
| airdecap-ng | **Decrypts** captures when the key is already known |
| airbase-ng | **Emulates an access point** to test client devices |

**B7.**

`ip a → airmon-ng check kill → airmon-ng start → airodump-ng scan → lock on target → confirm client → aireplay-ng deauth → aircrack-ng + wordlist → KEY FOUND → ls`

1. `ip a`: find the wireless adapter (wlo1). 2. `sudo airmon-ng check kill`: stop interfering processes such as wpa_supplicant. 3. `sudo airmon-ng start wlo1`: monitor mode (new interface wlo1mon). 4. `sudo airodump-ng wlo1mon`: passive scan of networks (channel, encryption, signal). 5. `airodump-ng -c 6 --bssid <BSSID> -w ./handshake wlo1mon`: lock onto one network and save packets to a file. 6. Confirm a connected client in the station list. 7. `aireplay-ng --deauth 3 -a <BSSID> -c <client>`: kick the client off so it reconnects and the **WPA handshake** is captured. 8. `aircrack-ng -w wordlist.txt -b <BSSID> handshake-09.cap`: test the wordlist against the handshake. 9. **KEY FOUND**: the weak, dictionary-style test password was in the list. 10. `ls`: the .cap file, logs and wordlist. Everything is just reading and writing files.

**B8.**

| | WEP (1997) | WPA2 (2004) | WPA3 (2018) |
|---|---|---|---|
| Encryption | RC4 with short, reused IVs | AES-CCMP | AES + SAE ("Dragonfly") handshake |
| Weak point | Keys leak from captured traffic, cracked in minutes | Anyone who records a login can guess the password **offline** | Offline guessing blocked; "transition mode" can be downgraded |
| Verdict | **Broken: never use** | Safe only with a strong password | The current standard |

**B9.** With WPA2 the AES cipher is strong. The weak link is the **human-chosen password**. Search space: 8 lowercase letters ≈ **2.1 × 10¹¹**; 8 mixed-case letters and digits ≈ **2.2 × 10¹⁴**; 12 mixed-case letters and digits ≈ **3.2 × 10²¹**, about **15 million times** the 8-character space. Each extra character multiplies the work. But a dictionary word or common password cuts it to almost nothing, because attackers try wordlists first. That is exactly why the demo found the key.

**B10.** (1) **Permission**: written authorization and an agreed scope (which networks, when and how). (2) **Discovery**: map the networks and devices in scope. (3) **Assessment**: check configuration and password strength against known weaknesses. (4) **Report**: explain the findings in plain language and recommend fixes. **Steps 1 and 4** separate an audit from a crime: the middle steps are technically what an attacker does. Laws the team named: South Korea's Information and Communications Network Act, the US Computer Fraud and Abuse Act, the UK Computer Misuse Act 1990 and Russia's Criminal Code Article 272.

**B11.** (1) Switch to **WPA3** (WPA3-only once every device supports it). (2) Require **PMF** (802.11w) to block forced disconnects. (3) Use a **long passphrase**: 12+ random characters or several unrelated words. (4) Turn off **WPS**: its PIN is a long-known weak spot. (5) **Update the firmware** to patch flaws like KRACK. (6) Put **guests and IoT** devices on a separate network.

### Team 3: CyberChef

**B12.** CyberChef is a **free, open-source, web-based tool developed by GCHQ** for analyzing, encoding, decoding, encrypting, decrypting and transforming data. It is special because it has **600+ built-in operations**, processes data **directly in the browser**, and works with simple **drag-and-drop** "recipes" (operations chained together, as in the multi-layer challenge 11).

**B13.** **Encoding** changes how data is represented so it can be stored or transmitted: Base64 (binary to text using 64 characters), Hex (base-16, 0–9 and A–F), URL/percent encoding (`%20` = space), binary (0s and 1s). It uses **no secret**: anyone who applies the matching decoding operation can read it, so it gives **no confidentiality**. **Encryption** hides meaning using a **key**: the Caesar shift moves every letter by one fixed number (ROT13 is the special case with a shift of 13); Vigenère uses a **keyword**, so different letters move by different amounts. Note that Caesar and ROT13 are trivial to break, because there are only 25 possible shifts.

**B14.** **EXIF** is metadata stored inside images: camera model, date, time, location and camera settings. The challenge photo (Google Pixel 7a) contained **GPS coordinates** and a hidden flag in the user comment (`CTF{metadata_outlives_the_photo}`), even though its description said "do not publish". Lesson: a shared photo can reveal **where and when** it was taken. Strip the metadata before publishing. Challenge 8 made the same point about **response headers** that expose too much information.

**B15.** Recognize the format from its characters: Base64 uses A–Z, a–z, 0–9, + and / with `=` padding; hex uses only 0–9 and A–F; binary uses only 0s and 1s; `%xx` codes mean URL encoding; readable but scrambled letters suggest ROT13, Caesar or Vigenère. Apply the **matching decode operation** in CyberChef, check whether the output is readable, and if not, chain another operation (data can be encoded **more than once**). For images or web responses, inspect the **metadata (EXIF) or headers**. CyberChef's "Magic" operation can suggest likely decodings automatically (added: this was not on the team's slides).

### Team 4: Ghidra

**B16.** **Reverse engineering** works **backward from a compiled program** to understand its structure and behavior. Workflow:

`Program file (EXE, DLL, ELF, .so) → Analysis (architecture, functions, strings) → Interpretation (assembly + pseudocode) → Findings (documented with evidence)`

Uses: **malware and vulnerability research**, **compatibility and legacy software analysis**, **digital forensics and technical learning**.

**B17.** A **disassembler** translates machine instructions into **assembly** for the selected CPU architecture. A **decompiler** produces readable **C-like pseudocode** from machine code. **No**: Ghidra does **not** recover the original source code exactly. The pseudocode is an **approximation** that helps analysts reason about the program, and it can be imperfect or misleading.

**B18.** Target: an Android APK was extracted, and its **native ARM64 library** `lib/arm64-v8a/libimage_processing_util_jni.so` was imported. Workflow: **Extract** (open the APK, take out the library) → **Import** (into a non-shared Ghidra project) → **Analyze** (Auto-Analyze; review architecture and symbols) → **Inspect** (open the JNI function in the Decompiler). Findings: **ELF shared library, 64-bit little-endian AArch64**; JNI function `Java_androidx_camera_core_ImageProcessingUtil_nativeConvertAndroid420ToABGR`; calls to the **AndroidBitmap and ANativeWindow** APIs; control flow: get buffers → lock a Surface window → call internal routines → unlock/release. They **separated confirmed evidence from assumptions**.

**B19.** **Strengths:** free and open source; many file formats and processor architectures; integrated disassembler, decompiler and analysis tools; extendable with scripts and plugins; good documentation and community. **Limitations:** needs practice to read low-level code; decompiler output can mislead; obfuscation and packing make analysis harder; it does **not** automatically prove whether software is safe or malicious. *"A tool supports investigation; the analyst still validates conclusions."* **Comparison:** IDA is powerful but advanced features may need a paid license; Binary Ninja is commercial; radare2/Cutter is open source but has a steeper learning curve.

### Team 5: OWASP Dependency-Check

**B20.** Modern applications **reuse libraries, frameworks and packages**. A vulnerable third-party component brings in risk **even if your own code is secure** (inherited exposure), so teams need an inventory of components, versions and advisories. SCA answers: **WHAT?** which components are present; **WHICH?** which versions fall in known vulnerable ranges; **SO WHAT?** how to prioritize remediation.

**B21.**

`NVD records (CVE + affected versions) → Dependency-Check downloads/updates local data → Scan compares detected components → HTML report lists matches`

Dependency-Check analyzes project files and dependency evidence (package metadata, file fingerprints), identifies products and versions, and maps them to vulnerability records (**CVEs**) using **NVD** data from NIST and other sources. An **NVD API key** speeds up the data download (`--updateonly --nvdApiKey KEY`). The output is a report (HTML, JSON or XML) of matched findings **for investigation**.

**B22.** `--project "WebGoat"`: labels the scan. `--scan "<path>"`: the folder or file to analyze (it must be the correct extracted project path). `--out "C:\reports"`: where the report is written (`dependency-check-report.html`). `--format HTML`: a browser-readable report. `--noupdate`: **skip the database update** and use the locally cached data, so refresh the NVD data separately when you need current records.

**B23.** Dependency-Check 13.0.0 scanned **97 dependencies (94 unique)** and found **9 vulnerable dependencies** with **45 vulnerabilities** (0 suppressed). Examples: Bootstrap 3.1.1 (Medium, 8 CVEs), several **jQuery** and **jQuery UI** versions (Medium; an asterisk marks a known exploited vulnerability), and **Underscore 1.10.2 (High)**. Example CVE-2016-7103: jQuery UI **XSS**, CVSS 6.1 = Medium. A match is **not proof of exploitability**: you still need to check the affected version, whether the vulnerable **code path is reachable**, the configuration, exploitability and whether a patch exists. Findings may be **false positives**, and the scan was not a penetration test of a running WebGoat. After confirming a finding: **update to a fixed version and scan again**.

### Team 6: Deepfakes

**B24.** Deepfakes are **images, videos or audio generated or manipulated with AI**. AI analyzes facial features, voices or movements; machine-learning models then generate or modify media so a person seems to say or do things they never did. Four types: **face swapping, voice cloning, facial reenactment, AI-generated videos**.

**B25.** (1) **Financial fraud**: impersonating executives with fake video or voice instructions to transfer money. (2) **Social engineering**: using fake voices or videos to gain trust and trick employees into sharing confidential information. (3) **Misinformation**: spreading manipulated videos and false statements. (4) **Impersonation**: pretending to be another person online and damaging identity or reputation. Deepfakes make a deceptive request look **convincing** because it seems to come from a trusted person.

**B26.**

`Source face (features extracted) → Target media → AI processing (map, blend, align movement and lighting) → Output (realistic face swap)`

Setup: Python 3.12.10, a virtual environment, the required libraries, and two models (`inswapper_128_fp16.onnx`, `gfpgan-1024.onnx`) in the models folder. Live demo: about 36 ms latency at about 28.7 FPS (real-time). Detection: they uploaded their webcam output to **F-Secure**, which classified it as a **deepfake with a score of 91/100**. Deep-Live-Cam itself does **not** detect deepfakes. Detector limits: attackers adapt, datasets can be biased or incomplete, false positives hurt trust, and **no detector is 100% reliable**.

**B27.** **Verify authenticity** (multi-layer detection plus human review); **protect privacy** (minimize the personal data collected); **strengthen safeguards** (access controls, employee training, oversight); **use responsibly** (create synthetic media only ethically); **obtain consent**. For a video call: *"Seeing is no longer believing, verify before you trust."* Confirm the exact request through a **separate, known contact route** (call back on a known number) before acting.
