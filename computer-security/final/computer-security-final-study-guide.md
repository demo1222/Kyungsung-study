# FINAL STUDY GUIDE

**Computer Security** · Weeks 1–11 + the 6 team presentations

`Security basics → Accounts and malware → Networks and defense → Security testing labs → Team tools`

> **Scope note**
>
> This guide follows the professor's *Final Exam Guide* (Q1–Q101) **topic by topic and in the same order**, and explains each topic using the lecture slides, the labs and the team presentations. Each section heading shows which guide questions it prepares you for. The professor's short answers are written in **bold** where they appear, so you learn the expected wording along with the explanation.

> **Important: how to study**
>
> 1. Read a section here and understand the explanation. 2. Answer the matching guide questions (Q-numbers in the heading) from memory. 3. Check yourself against the guide. 4. For the team topics, finish with `final/prep/team-presentations-practice.pdf`.

## The Course as One Story

| Part | Weeks | Guide Q | The big question |
|---|---|---|---|
| Foundations | 1–2 | Q1–11 | What are we protecting, and how serious is the risk? |
| People and accounts | 3–4 | Q12–23 | How do attackers trick people and get into accounts? |
| Devices | 5 | Q24–29 | How does malware work, and how do we recover? |
| Networks | 6–7 | Q30–39 | How does traffic move, and how do we control it? |
| Security testing | 9–11 | Q40–74 | How do we find weaknesses ethically and prove a fix works? |
| Team tools | Presentations | Q75–101 | Wireshark, Aircrack-ng, CyberChef, Ghidra, Dependency-Check, deepfakes |

> **Key idea: the thread through every lab**
>
> Every tool in this course **collects evidence about one part of a system**. A good test always has the same shape: **observe the problem → explain the cause → apply a correction → repeat the same test to verify**. No single tool proves a whole system is secure.

## 1. Security Basics (Q1–5)

**Computer security** protects **information, systems and services** against **unauthorized access, improper change and disruption**. Those three dangers correspond to the three goals of the **CIA triad**:

| Goal | Professor's definition | Key question | Example failure | Example controls |
|---|---|---|---|---|
| **Confidentiality** | **Keeping information accessible only to authorized people** | Who may see it? | Grades posted publicly; someone reads your email | Passwords, MFA, permissions, encryption |
| **Integrity** | **Protecting information against improper change and destruction** | Is it correct and complete? | A submitted assignment is altered; a database is deleted | Access control, logs, version history, hashes, backups |
| **Availability** | **Keeping information and services usable by authorized people when needed** | Can people use it when needed? | LMS offline before a deadline; ransomware | Backups, redundancy, monitoring, recovery plans |

- Integrity and availability can fail **by accident** (a bug, a power cut, deleting the wrong row), with no attacker.
- One incident can hit all three goals. Example from class: **Mina's stolen university account**: private email read (C), assignment replaced and fake messages sent (I), locked out before a deadline (A).

### Defense in depth (Q5)

**Several protection layers reduce the harm when one control fails.** Layers include attentive users, strong authentication, updated devices, network controls, monitoring and backups. Any single control can fail, so another layer catches what the first one missed.

`People (make choices) → Process (says what to do) → Technology (blocks, detects, records, recovers)`

## 2. Assets, Threats and Risk (Q6–11)

### The five words

| Term | Professor's definition | Mina's account example |
|---|---|---|
| **Asset** | **Something valuable that needs protection** | Her account, email, grades, files |
| **Threat** | **A possible cause of harm to an asset** | An attacker (threats can also be accidental or physical) |
| **Vulnerability** | **A weakness that a threat can exploit** | A reused or phished password |
| **Control** | **A safeguard that reduces risk** | MFA, a unique password, backups |
| **Risk** | **The likelihood and impact of harm to an asset** | Losing privacy and grades before a deadline |

> **Do not confuse**
>
> The **threat** is the cause of harm (the attacker). The **vulnerability** is the weakness (an unpatched flaw). The **exploit** is the act of using the weakness. Example: **Equifax 2017**: attackers (threat) used an unpatched software flaw (vulnerability); the missing control was a **verified patch**.

**Asset value** comes from what the asset **does**, not its price. Two identical computers can have very different value if one shows a notice board and the other supports hospital care.

**Three kinds of threat:** malicious (WannaCry ransomware hit the NHS, 2017), accidental (GitLab deleted database data by mistake, 2017), physical (the Kakao data-center fire, 2022).

### Controls: prevent, detect, recover

`PREVENT: patch a known flaw → DETECT: watch logs for unusual access → RECOVER: restore from a tested backup`

- A patch must be **applied and checked**, not just announced (the Equifax lesson).
- A backup is only proven when a **restore has been tested** (the GitLab lesson).

### Risk matrix (Q11)

**Risk score = likelihood × impact**, each rated 1–3.

| Likelihood ↓ / Impact → | 1 Minor | 2 Serious | 3 Severe |
|---|---|---|---|
| **3 Likely** | 3 Medium | 6 High | **9 High** |
| **2 Possible** | 2 Low | 4 Medium | 6 High |
| **1 Unlikely** | 1 Low | 2 Low | 3 Medium |

**1–2 = Low, 3–4 = Medium, 6–9 = High.** Guide answer: **a likelihood of 3 and an impact of 3 give 9: High**. Always show your working, for example "L 2 × I 3 = 6 → High".

| Control | What it lowers |
|---|---|
| A verified **patch** | **Likelihood** (closes the route in) |
| A tested **restore** | **Impact** (less is lost) |

## 3. Social Engineering and Phishing (Q12–17)

**Social engineering** = **using deception to influence a person into taking an unsafe action**. It attacks the **human**, not the code: trust, emotion, habits and a busy moment.

- **Pretext** = the invented story ("your scholarship payment failed"). **Requested action** = what the attacker wants (a password, a code, money, installing an app). The story may be believable, so **judge the action**.
- **Pressure levers:** authority ("I'm from the court"), fear, urgency ("ten minutes"), familiarity ("it's me, new number"), reward, curiosity, and secrecy ("keep this private").

### Phishing labels

| Label | Professor's definition | What the label describes |
|---|---|---|
| **Phishing** | **A deceptive message that seeks information or an unsafe action** | The broad category |
| **Spear phishing** | **Phishing tailored to a specific person, role or group** | The **targeting** |
| **Smishing** | **Phishing through SMS or text messages** | The **text** channel |
| **Vishing** | **Phishing through voice contact** | The **voice** channel |

One attack can carry several labels: a text that uses your project name and pretends to be your tutor is **smishing + spear phishing + impersonation**.

**Class cases:** the **Uber 2022 MFA fatigue** attack (after repeated prompts, a tired contractor approved one); **Twilio 2022** (texts impersonating IT led staff to fake login pages); the **Hong Kong deepfake meeting** (about HK$200 million transferred after a fake video call with the "CFO").

### Warning signs and the correct response (Q17)

`Unexpected (new contact, unusual login) → Pressure (deadline, threat, secrecy) → Sensitive action (password, code, money, device access)`

Correct response: **Pause. Verify the exact request through a separate, trusted contact route. Report it through the official channel.**

- **Read the hostname from the right:** `campus.example.verify-now.test` belongs to `verify-now.test`, not to campus.example.
- Logos, display names and even **HTTPS** are easy to imitate. Open the official site yourself instead of using the message's link.
- **Recognition is not authorization:** "it looks like my manager" is not a verification.
- **Reporting in Korea:** **112** and your bank for money or voice phishing (request payment suspension), **118 (KISA)** for suspicious texts or apps, **university IT** for campus accounts.

## 4. Identity and Access Control (Q18–23)

### Three separate checks

| Check | Professor's definition | Campus example |
|---|---|---|
| **Identification** | **Claiming an identity, such as entering a username** | "I am mina.student." |
| **Authentication** | **Checking the proof supplied for a claimed identity** | The password matches |
| **Authorization** | **Checking permission to perform an action on a resource** | May Mina edit grades? No. |

> **Important**
>
> An accepted password can belong to the **wrong person**. Authentication succeeding does **not** mean every later request should be allowed: each request still needs an authorization check.

### How attackers get into accounts

| Route | What the attacker uses | Defense |
|---|---|---|
| Password guessing | Likely password candidates | Attempt limits, strong passwords |
| **Credential stuffing** | **Username and password pairs leaked from another service** | A **unique password per service** |
| Phishing | A deceptive request for proof | Phishing-resistant authentication (passkeys, FIDO keys) |
| Recovery/session abuse | Weak recovery or a stolen session | Secure recovery and session controls |

- **Online guessing** goes to the login server, so attempt limits and monitoring slow it. **Offline guessing** tests a **stolen hash** on the attacker's own computer, so rate limits and login MFA **do not help**; only a slow password-hashing scheme (e.g. **Argon2id**) with a **unique salt** does.
- **CyberChef hash activity:** hashing each candidate with SHA-256 and comparing found that `campus123` matched the target. **The hash was not decrypted**: a guess produced the same hash.
- Guessing cost: 4-digit PIN = 10,000 possibilities; 6-digit = 1,000,000.

### Passwords and MFA (Q21)

- NIST SP 800-63B-4: at least **15 characters** for password-only sign-in (8 if used within MFA). Long, random, **unique**, best kept in a **password manager**.
- **MFA** combines **different factor types**: something you **know** (password, PIN), **have** (phone, authenticator app, security key), **are** (fingerprint, face).
- Guide answer: **password + authenticator code is MFA because it combines something you know with something you have.** Password + security question is **know + know**, so it is **not** MFA.
- MFA must be enforced on the **server**: in the PortSwigger "2FA simple bypass" lab, the account page opened by requesting it directly while MFA was still pending.

### Roles, scope and least privilege (Q23)

**Least privilege** = **giving an account only the access needed for its assigned work**. **Roles grant actions** (read or edit grades); **scope limits resources** (own record, assigned section, assigned course).

| Failure | Example | Missing boundary |
|---|---|---|
| **Horizontal** | Mina reads Joon's record | **Another user's** resource |
| **Vertical** | A student changes course grades | A **more privileged** action |

Access must change with the job: **join** (create a personal account), **change** (replace old scope), **leave** (remove access, revoke sessions). Shared logins destroy individual accountability.

## 5. Malware and Endpoint Security (Q24–29)

**Malware** = **software intended to cause harm**. Name it by **what it does**, not by its name or a symptom.

| Type | Behavior | Class example | Main defense |
|---|---|---|---|
| **Virus** | **Infects other files**; runs when an infected file is executed | Sality | Don't run or share untrusted files |
| **Worm** | **Spreads between systems without each user opening an infected file** | Conficker; WannaCry (via SMB) | Fast patching, segmentation |
| **Trojan** | **Malicious software disguised as a useful program** | SocGholish fake browser update | Trusted sources only |
| **Ransomware** | **Encrypts data or blocks access** (may also steal data) | WannaCry | **Protected, tested backups**; paying does not guarantee recovery |
| **Spyware / keylogger** | Collects information; a **keylogger records keystrokes, including sensitive information** | Spyware.KeyLogger | Endpoint protection, monitoring |
| **Bot** | Lets a remote operator use the device | Neutrino Bot | Monitoring |

> **Do not confuse**
>
> A **virus needs a user action** (running an infected file). A **worm spreads by itself** to reachable, unpatched systems. WannaCry was **ransomware that spread like a worm**.

**Infection story:** `Initial contact → Execution → Privilege → Persistence → Impact → Recovery`. Common paths: malicious messages, untrusted downloads, unpatched software, excessive privilege, USB media, weak configuration, supply chain.

**Endpoint controls:** updates (including firmware), endpoint protection, secure configuration, and backups that are **protected, separated and tested** (a connected backup can be encrypted too). Use **standard accounts** for daily work.

**If you suspect infection (Q29):** **stop sensitive work, report promptly to IT, and follow their instructions.** Don't keep experimenting, because you might destroy evidence. **Recovery = a trusted state:** clean system → weakness fixed → credentials reset (from another device) → data restored → monitored. Restoring files alone may **restore the weakness**.

## 6. Networking Fundamentals (Q30–35)

| Term | Professor's definition | Example |
|---|---|---|
| **IP address** | **Identifies a network interface used to send and receive packets** | 192.168.0.6 (it does **not** identify a person) |
| **Port** | **Identifies a service endpoint on a device** | 22 SSH, 53 DNS, 80 HTTP, 443 HTTPS, 8000 (our lab site) |
| **DNS** | **Looks up domain names and returns records such as IP addresses** | lms.example.com → 198.51.100.20 |
| **Switch** | **Connects devices within a LAN** (forwards frames by MAC address) | Lab computers and a printer |
| **Router** | **Forwards packets between networks** | Home/campus gateway to the Internet |

| | TCP | UDP |
|---|---|---|
| Professor's answer | **Reliable, ordered delivery** | **Sends datagrams without a TCP-style connection handshake** |
| Setup | Three-way handshake (SYN, SYN-ACK, ACK) | None |
| Typical use | Web (HTTP/HTTPS), SSH | DNS, DHCP, QUIC, streaming |

### HTTPS (Q35)

**HTTPS = HTTP protected by TLS.** **TLS encrypts web content in transit and supports server identity checks** (certificates).

| Does HTTPS... | Answer |
|---|---|
| Hide page content from a nearby observer? | **Yes**, when TLS works correctly |
| Prove the website is honest? | **No**: phishing sites can use HTTPS too |
| Protect data on an infected device? | **No**: endpoint security still matters |
| Hide IP addresses and timing? | **No** |

Named network risks: **evil twin** (fake Wi-Fi with a trusted name), **DNS spoofing** (false DNS answers; TLS still needs a valid certificate), **on-path attacker** (intercepts traffic; HTTP is exposed), **too much exposure** (services reachable that shouldn't be).

## 7. Network Defense and Secure Wi-Fi (Q36–39)

### Firewalls (Q36)

A **firewall allows or blocks network traffic according to rules**. A useful rule names **source → destination and service → decision** (e.g. guest network → payroll server, any service → **deny**). **Outbound** = your device starts the connection; **inbound** = another device connects to you.

**Week 7 firewall lab:** `curl --head https://google.com` works (before) → an outbound rule **W7_Block_Curl** blocks only `curl.exe` → curl fails but the **browser still works** (the rule targets one program) → delete the rule → curl works again (after). *A complete experiment shows: working, blocked, then working again.*

### IDS vs IPS (Q37)

| | IDS | IPS |
|---|---|---|
| Professor's answer | **Detects suspicious activity and alerts** | **Can also block detected traffic** |
| Example | Repeated unusual connections → a warning | An inline sensor drops traffic matching a known exploit |

- **False positive** = an alert for harmless activity (an approved scanner). **False negative** = harmful activity with **no alert** (an unfamiliar attack).
- Responding to an alert: **verify the source and permission, check the boundary, preserve evidence, report**.

### Segmentation (Q38)

**Network segmentation = separating network groups and controlling traffic between them.** Guests → Internet: allow. Guests → staff records server: deny. It limits unnecessary paths and how far an incident spreads. A different Wi-Fi name **alone** is not segmentation: there must be an enforced deny rule.

### Encryption boundaries

| Protection | Protects | Does not protect |
|---|---|---|
| WPA2/WPA3 | Device ↔ Wi-Fi access point | The rest of the Internet path |
| HTTPS (TLS) | Browser ↔ the site's TLS endpoint | Data on a compromised endpoint |
| VPN | Device ↔ VPN gateway (tunnel) | Traffic beyond the gateway |

The **http.cap** Wireshark activity showed a readable HTTP request: **GET**, host **www.ethereal.com**, path **/download.html**, TCP port **80**. With HTTPS this content would not be readable.

### Secure Wi-Fi (Q39)

| Mode | Use |
|---|---|
| **WPA3-Personal** | **Preferred when all devices support it** (guide answer) |
| WPA2/WPA3 transitional | Compatibility: new devices use WPA3, old ones WPA2 |
| WPA2-Personal with AES | When WPA3 is unavailable |
| WEP, WPA/TKIP, Open | **Avoid** |

**Router hardening:** the **Wi-Fi password** (to join) and the **router admin password** (to change settings) are different, and both must be strong; disable remote admin if unused; install firmware updates; **disable WPS** if not needed.

## 8. Security Testing: Purpose and Evidence (Q40–44)

**Ethical hacking** = **testing a system with permission to find and help fix security weaknesses**.

> **Important: why permission (Q41)**
>
> **Testing affects other people's systems and data. The owner must approve the test and its scope.** "Reachable" does not mean "allowed". The commands can be identical; **permission, scope and responsible reporting** separate a test from a crime.

The week 9 lab's written scope: **target** = only the Linux Mint laptop at 192.168.0.6; **test** = one TCP port (8000) and our practice website; **data** = fictional students only; **network** = our private router, no other devices, no port forwarding.

| Principle | Professor's answer |
|---|---|
| Purpose of a security tool (Q42) | **To collect evidence about a particular part of a system's security** |
| Why compare before and after a correction (Q43) | **To check whether the correction changed the behaviour as intended** |
| Can one tool prove a whole system secure? (Q44) | **No. Each tool examines a particular part of the system** |

`Record the problem → Explain the cause → Correct it → Repeat the same test to verify`

## 9. Nmap (Q45–49)

**Nmap (Network Mapper)** sends test traffic and reports what it can reach. It is **mainly used for discovering network devices and services, and checking which services are reachable**. Security teams use it **to identify exposed services and review whether they should be accessible**.

### The two-computer lab

| Device | Role | Address |
|---|---|---|
| Windows 11 desktop | Tester: Nmap and browser | 192.168.0.21 |
| Linux Mint laptop | Target: Python web server | 192.168.0.6 |
| Home router | Connects them | 192.168.0.1 |

### The command

`nmap -sT -Pn -p 8000 192.168.0.6`

| Part | Meaning |
|---|---|
| `-sT` | Try ordinary **TCP connections** |
| `-Pn` | Skip the usual host-discovery check and test the target directly |
| `-p 8000` | Check only port 8000 |
| `-sV` (optional) | Identify the service (it reported a **Python HTTP server**) |

| Port state | Meaning |
|---|---|
| **open** | A service accepts the connection |
| **closed** | The host answers, but nothing listens on that port |
| **filtered** | Filtering (e.g. a firewall) prevents a clear answer |

### What we observed

- **Before** the web server started: port 8000 **closed**. **After** `python3 -m http.server 8000 ...`: port 8000 **open**. Guide answer (Q47): **Nmap showed that the web service was accepting network connections.**
- **Nmap did not open the service (Q48).** **The web server opened the service. Nmap tested it and reported the result.**
- **Open does not mean insecure (Q49).** **It shows that the service accepts connections. Its security still needs assessment.**
- `ping` only shows that the host replies to ICMP; it does not prove security. `http-alt` is only a **port label**, not proof of which program is running.

### Useful Linux commands from the lab

| Command | Meaning |
|---|---|
| `pwd`, `ls`, `cd ~` | Current folder, list files, go home |
| `mkdir -p ~/ethical-lab/exposed` | Make a folder (and missing parents) |
| `echo 'x' > f` / `>> f` | Write (replace) / append text |
| `printf 'a\nb\n'` | Print with new lines |
| `cat f` | Show a file |
| `hostname -I`, `ip -4 -br addr` | Show this computer's IP addresses |
| `sudo ufw status verbose` | Show the firewall (UFW) state |
| `Ctrl + C` | Stop the running server |

## 10. Website Exposure (Q50–54)

**The problem (Q50):** **a visitor could read a fictional private file without logging in.**

| Stage | Server command (key part) | Homepage | `/students.txt` |
|---|---|---|---|
| 1. Exposed folder | `--directory ~/ethical-lab/exposed` | Lists all files | **200**: fictional records visible |
| 2. Add `index.html` | same folder | Shows a homepage | **200: still visible** |
| 3. Serve the safe folder | `--directory ~/ethical-lab/safe` | Public page | **404 Not Found** |
| 4. Local-only | `--bind 127.0.0.1` | Works only on Mint itself | Desktop cannot connect; Nmap: **closed** |

- **Why it was exposed (Q51):** **the server included the file in the folder it published.** There was no password at all: we bypassed nothing.
- **Hiding the link did not help (Q52):** **a visitor could still request the file directly** (`http://192.168.0.6:8000/students.txt`). Hiding a link is **not** access control.
- **The correction (Q53):** **the server published only the public folder, which excluded the private file.**
- **The proof (Q54):** **the private file was no longer available (404), while the public homepage still worked (200).** Checked in the browser and with `curl.exe -I` (HEAD request, shows the status).

| Control | What it changes |
|---|---|
| `--directory` | **Which files** are published |
| `--bind` | **Which address listens** (127.0.0.1 = localhost only) |
| Firewall rules | **Which traffic** is allowed to reach the port |

> **Key idea**
>
> A fix is only proven by **repeating the exact same test** (the same file URL) after the change, and checking that legitimate use still works.

## 11. Burp Suite (Q55–64)

**Burp Suite** is **mainly used for examining and testing the web messages exchanged between a browser and a server**. Community Edition (free) gives us **Proxy + HTTP history, Intercept and Repeater**. The automated vulnerability scanner is a Professional-only feature.

| Tool | Question it answers (Q59) |
|---|---|
| Nmap | Is a network service reachable on this port? |
| Browser | What page does this URL show? |
| **Burp** | **What exact request goes out, and how does the server answer?** |

### How Burp sits in the lab

`Burp's browser (Windows) → Burp Proxy 127.0.0.1:8080 → Target website 192.168.0.6:8000`

**8080 is Burp's local proxy port; 8000 is the target website's port.** Don't confuse them.

### HTTP messages

| Part | Example | Meaning |
|---|---|---|
| Request line | `GET /readme.txt HTTP/1.1` | Method, path, version |
| Host header | `Host: 192.168.0.6:8000` | Website address and port |
| Status | `200 OK` / `404 Not Found` / `304 Not Modified` | Result of the request |
| Headers | `Content-type: text/plain` | Details about the response |
| Body | `Public information only` | The actual page, file or error |

`304 Not Modified` appeared because the browser sent `If-Modified-Since`: "I already have this file. Has it changed?"

### Burp features

| Feature | What it does | Guide answer |
|---|---|---|
| **Proxy / HTTP history** | Records requests and responses | **Lets the tester inspect requests and the server's responses** (Q56) |
| **Intercept** | Holds a request until you click Forward | **Inspect the request before allowing it to continue to the server** (Q57) |
| **Repeater** | Edit one request and resend it manually | **To change a request and send it again, then compare the response** (Q58) |
| Target → Add to scope | Limits history to the authorized target | Keeps evidence focused |

### The investigation

| Request in Repeater | Before the fix | After the fix |
|---|---|---|
| `GET /readme.txt` | 200, public text | — |
| `GET /students.txt` | **200 + fictional student record, no login** | **404** |
| `GET /missing-demo.txt` | 404 (a genuinely missing file) | — |
| `GET /` | 200, public homepage | **200** (still works) |

- **What the private-file test revealed (Q60):** **the server returned fictional student data without requiring a login.**
- **Why request a file with no homepage link (Q61):** **to check whether the server still allowed direct access to it.**
- **Why inspect the content (Q62):** **the content showed exactly which information the server disclosed.** A **200 alone is not enough**: read the body.
- **Why repeat after the fix (Q63):** **to confirm that the server no longer returned the private data.**
- **Did Burp fix the website (Q64)?** **No. We corrected the server's published folder and used Burp to verify the result.**

**Finding report structure:** issue → evidence (`GET /students.txt` returns the record) → cause (the file is in the published folder) → correction (publish `safe`) → verification (private URL 404, homepage 200).

> **Do not confuse**
>
> **404 does not mean the server is down**: the server answered with an HTTP response. **Intercept off does not erase history.** **200 does not mean secure.**

## 12. Gophish and Mailpit (Q65–74)

| Tool | Professor's definition | Role in the lab |
|---|---|---|
| **Gophish** | **Creating authorized phishing simulations and recording the resulting campaign events** | Builds the email and landing page, sends the campaign, records clicks |
| **Mailpit** | **Capturing test email and displaying it for inspection** | A local test inbox, so no real mailbox is needed |

**Together (Q67):** **Gophish sent the simulation email. Mailpit let us receive and inspect it in the lab.**

### Four addresses, four jobs

| Address | Job |
|---|---|
| `https://127.0.0.1:3333` | Gophish **admin** page (desktop only) |
| `127.0.0.1:1025` | Mailpit **SMTP receiver** (Gophish sends mail here) |
| `http://192.168.0.21:8025` | Mailpit **web inbox** (desktop or Mint) |
| `http://192.168.0.21:8088` | Gophish **classroom landing page** (the email link) |

**SMTP** (Simple Mail Transfer Protocol) carries email to the receiver.

### Building the campaign

`Sending profile (SMTP → Mailpit) → Test email → Group (Alex Student) → Email template → Landing page → Campaign → Launch`

- **Template HTML:** `<p>Hello {{.FirstName}},</p>`, "Please confirm your trip seat before 5 pm", `<a href="{{.URL}}">Open trip details</a>`. `{{.FirstName}}` inserts the recipient's name; `{{.URL}}` inserts **that recipient's tracked link** (it ends in `?rid=...`, the recipient ID).
- **Landing page:** "This is our classroom simulation". **Capture Submitted Data and Capture Passwords were left OFF.**
- **Two errors fixed in class:** (1) `501 5.5.4 invalid FROM parameter`: SMTP From must be **only the email address**; the display name ("Campus Club") goes in the template's Envelope Sender. (2) The HTML was pasted as escaped text (`&lt;p&gt;`), so the code showed as text; fix it in **Source** mode. An already sent email **cannot be changed** by editing the template: send a new campaign.

### What the results prove and do not prove

| Event | What it means | Limit |
|---|---|---|
| Email Sent | The SMTP receiver (Mailpit) accepted it | **Does not prove delivery to Gmail** (Q68) |
| Email Opened | An open event was logged | Cannot prove anyone read it |
| **Clicked Link** | **A request reached the recipient's tracked campaign link** (Q72) | Not a full measure of anyone's skill |
| Submitted Data = 0 | The page collected nothing | **No password was stolen** (Q73) |

- **Why fictional recipients (Q69):** **to demonstrate phishing without involving real recipients or collecting their credentials.**
- **How it demonstrated phishing (Q70):** **a believable email encouraged the recipient to open a linked page.** After the click, **the classroom landing page opened, and Gophish recorded a link-click event** (Q71).
- **Safer habit (Q74):** **check unexpected requests and link destinations** (hover over the link), **then verify through a separate trusted route.**

> **Important**
>
> The same tool can be misused by criminals. The lab is ethical because it is **authorized, local, uses fictional recipients, and collects no data**.

## 13. Team 1: Wireshark (Q75–79)

**Wireshark** is a **free, open-source network protocol analyzer**, **mainly used for capturing and examining network traffic packet by packet**.

`Capture (collect packets) → Filter (find relevant traffic) → Inspect (read packet fields) → Explain (understand the behavior)`

**Uses:** troubleshooting (failed connections, retransmissions, DNS issues), learning protocols, security analysis (unusual destinations, ports, repeated attempts). *"Wireshark provides visibility. Human analysis provides meaning."*

**Setup:** installed from wireshark.org on Windows with **Npcap** (the packet-capture component; USBPcap was not needed). Capture on the active Wi-Fi interface, stop with the red square button.

### Reading a packet (Q76)

| Layer | Protocol | Information |
|---|---|---|
| Link | Ethernet II | **MAC addresses** |
| Network | IPv4 | **Source and destination IP addresses** |
| Transport | TCP / UDP | **Ports**, flags, sequence numbers |
| Application | DNS, TLS, HTTP | What the application is doing |

Guide answer: **source and destination addresses, the protocol, and details of the communication.**

### The demonstrations (Q77: connection setup, DNS lookups, ping)

| Demo | Command | What Wireshark showed |
|---|---|---|
| TCP connection setup | `curl` to an HTTPS site (port 443) | Three-way handshake: **SYN → SYN-ACK → ACK** |
| DNS lookup | `nslookup example.com` | Query and response; **A record = IPv4**, **AAAA record = IPv6** |
| UDP traffic | — | DNS, DHCP, QUIC (connectionless, no handshake) |
| Ping | `ping 8.8.8.8` | ICMP **Echo Request** 192.168.200.147 → 8.8.8.8 and **Echo Reply** back |

ICMP carries diagnostic messages and is **not** a transport protocol. DNS commonly uses **UDP port 53** (sometimes TCP).

### Filters (Q78)

**Display filters focus on the relevant packets without deleting the rest of the capture.** Examples: `tcp`, `udp`, `dns`, `icmp`, `tcp.flags.syn == 1`, `dns.qry.name == "example.com"`.

**Evidence:** save as **.pcapng** (File → Save As), reopen later, and share it for further analysis. A capture holds only what was collected in that session.

### Limits and responsibility (Q79)

- **A normal capture cannot show readable HTTPS page content: TLS encrypted the application content.**
- Capture only **your own** traffic or networks you are **authorized** to monitor; captures may contain private data.
- One packet does not prove an attack happened: you need context and patterns.

## 14. Team 2: Aircrack-ng (Q80–84)

**Aircrack-ng** is a **free, open-source suite of command-line tools** for **auditing the security of authorized Wi-Fi (802.11) networks**. Released in 2006, written in C, GPL v2, latest stable version 1.7 (2022), runs on Linux, BSD and macOS. Its four jobs: **monitoring, attacking (simulated), testing (card/driver), cracking (testing key/passphrase strength)**.

### Wi-Fi protocols

| | WEP (1997) | WPA2 (2004) | WPA3 (2018) |
|---|---|---|---|
| Encryption | RC4, short reused IVs | AES-CCMP | AES + **SAE ("Dragonfly")** handshake |
| Weakness | Keys recovered from traffic in minutes (FMS attack, 2001) | A recorded handshake lets attackers **guess the password offline** with no rate limit; **KRACK** (2017) was patched | Offline guessing blocked; **transition mode** can be downgraded |
| Verdict | Broken: never use | Safe only with a strong password | Current standard |

### The six tools

| Tool | Job |
|---|---|
| **airmon-ng** | Switch the card into **monitor mode** (see all nearby frames) |
| **airodump-ng** | **Capture** frames, list networks (channel, encryption, signal) |
| **aireplay-ng** | **Inject** frames (e.g. deauthentication) |
| **aircrack-ng** | **Test** keys/passphrases against a capture |
| airdecap-ng | Decrypt a capture when the key is known |
| airbase-ng | Pretend to be an access point to test clients |

### The demo (Q81–82)

`ip a → airmon-ng check kill → airmon-ng start wlo1 → airodump-ng scan → lock on BSSID + channel → aireplay-ng --deauth → aircrack-ng -w wordlist → KEY FOUND`

1. Find the adapter (`wlo1`), stop interfering processes (wpa_supplicant), enable monitor mode (`wlo1mon`).
2. Scan passively, then capture one network (`-c 6 --bssid <BSSID> -w handshake`) and confirm a connected client.
3. **Deauth** the client so it reconnects. **The capture records the connection handshake between the Wi-Fi client and the access point** (Q81).
4. **The password test checked candidate passphrases from a wordlist against the captured handshake** (Q82) → **KEY FOUND**, because the test network used a weak dictionary password on purpose.

### Lessons (Q83–84)

- **Not every password can be found (Q83):** **the demonstration depended on testing a wordlist that contained the correct passphrase.**
- **Main lesson (Q84):** **predictable Wi-Fi passwords are easier to guess. Long, unique passphrases strengthen protection.**

| Password | Possible combinations |
|---|---|
| 8 lowercase letters | 2.1 × 10¹¹ |
| 8 mixed-case letters + digits | 2.2 × 10¹⁴ |
| 12 mixed-case letters + digits | 3.2 × 10²¹ (≈ 15 million × the 8-character space) |

A dictionary word cuts all of this to almost nothing, because attackers try wordlists first.

**Ethics:** a professional audit has four steps: **permission → discovery → assessment → report**. Steps 1 and 4 separate an audit from a crime. Laws named: Korea's Information and Communications Network Act, the US CFAA, the UK Computer Misuse Act 1990.

**Defend your Wi-Fi:** WPA3, **PMF (802.11w)** to block forced disconnects, a 12+ character passphrase, **WPS off**, firmware updates, a separate guest/IoT network. Aircrack-ng has no direct attack on WPA3-SAE or on long random passwords.

## 15. Team 3: CyberChef (Q85–86)

**CyberChef** is a **free, open-source, browser-based tool developed by GCHQ** (UK Government Communications Headquarters). It is **mainly used for transforming and analyzing data, including decoding encoded text**. It has **600+ operations**, works in the browser, and chains operations into **drag-and-drop "recipes"**. The team solved 12 CTF-style challenges.

| Challenge | Technique | What it is |
|---|---|---|
| 1 | **Base64** | Encodes binary data as text using 64 characters (often ends in `=`) |
| 2 | **Hex** | Base-16: digits 0–9 and A–F |
| 3 | **Reverse** | Text written backwards |
| 4 | **ROT13** | Each letter shifted **13** places |
| 5 | **URL decode** | Percent codes back to characters (`%20` → space), e.g. in a web server log |
| 6 | **Binary** | 0s and 1s → text |
| 7 | **EXIF metadata** | Photo data: camera (Pixel 7a), date, **GPS location**; flag `CTF{metadata_outlives_the_photo}` |
| 8 | **Response headers** | A server's headers exposed too much information |
| 9 | **Caesar shift** | Every letter moved by **one fixed** number |
| 10 | **Vigenère** | A **keyword** gives **different** shifts per letter |
| 11–12 | **Multi-layer** | Data encoded **more than once**: chain several operations |

> **Key idea: encoding vs encryption**
>
> **Encoding** (Base64, hex, URL, binary) only changes the representation and uses **no secret**: anyone with the matching decoder can read it, so it is **not protection**. **Encryption** (Caesar, Vigenère) uses a **key**, although Caesar and ROT13 are trivially weak.

**What the demos showed (Q86):** **encoded messages became readable when we applied the matching decoding operation.** Security lessons: hidden data is not safe data; **strip EXIF** before publishing photos; servers should not leak information in headers.

## 16. Team 4: Ghidra (Q87–91)

**Ghidra** is a **software reverse-engineering framework** released by the **U.S. NSA** (public release **March 5, 2019**, source code April 4, 2019). It is **mainly used for understanding how a compiled program works when its original source code is unavailable**.

**Reverse engineering** works backward from a compiled program:

`Program file (EXE, DLL, ELF, .so) → Analysis (architecture, functions, strings) → Interpretation (assembly + pseudocode) → Findings (with evidence)`

Uses: **malware and vulnerability research**, compatibility and legacy software, digital forensics and learning.

### Main features (Q88)

| Feature | What it does |
|---|---|
| **Disassembler** | Machine code → **assembly** for the CPU architecture |
| **Decompiler** | Machine code → **C-like pseudocode** |
| Function graph | Control flow and branches inside a function |
| Symbol and string search | Names, imported APIs, messages, constants |
| **Cross-references** | Where a function, string or address is used |
| Scripting and extensions | Automate analysis, add workflows |

Guide answer (Q88): **program functions, their calls, and readable pseudocode describing the logic.**

### The lab

- **Setup:** install a 64-bit JDK → download from GitHub releases → extract → run `ghidraRun.bat` → create a **Non-Shared Project** → File → Import File → open in **CodeBrowser** → **Auto-Analyze**.
- **Target:** a **native ARM64 library from an Android APK**, `lib/arm64-v8a/libimage_processing_util_jni.so`.
- **Findings:** an **ELF shared library, 64-bit little-endian AArch64**; the JNI function `Java_androidx_camera_core_ImageProcessingUtil_nativeConvertAndroid420ToABGR`; calls to the **AndroidBitmap** and **ANativeWindow** APIs. Flow: get buffers → **lock** a Surface window → call internal routines → **unlock/release**.
- They **separated confirmed evidence from assumptions**, and kept the original file unchanged.

### Limits (Q89–91)

- **In security work (Q89):** **it helps analysts understand suspicious software and locate weaknesses in program logic.**
- **Pseudocode is not the original source (Q90):** **it provides an approximation that helps analysts understand the program.** Decompiler output can be imperfect or misleading.
- **Opening a file is not a verdict (Q91):** **a malware conclusion requires evidence about the program's behaviour.** "A tool supports investigation; the analyst still validates conclusions."
- Other limits: it takes practice, and **obfuscation and packing** make analysis harder. Similar tools: IDA (powerful, paid features), Binary Ninja (commercial), radare2/Cutter (open source, steeper learning curve). Ghidra is free, integrated and supports many architectures.

## 17. Team 5: OWASP Dependency-Check (Q92–96)

**OWASP Dependency-Check** is a **Software Composition Analysis (SCA)** tool, **mainly used for finding known vulnerabilities associated with a project's software dependencies**.

**Why dependencies matter (Q94):** **a vulnerable third-party library can introduce risk into an application**, even when your own code is secure ("inherited exposure"). SCA answers **WHAT** components are present, **WHICH** versions are known to be vulnerable, and **SO WHAT** (how to prioritize fixes).

### How it works

`NVD records (CVE + affected versions) → Dependency-Check updates its local data → Scan matches project components → HTML report`

| Term | Meaning |
|---|---|
| **NVD** | National Vulnerability Database, maintained by **NIST** |
| **CVE** | An identifier for one publicly disclosed vulnerability |
| **CVSS** | A common **severity score** (0–10) |
| **CPE** | A standard description of affected products and versions |
| **NVD API key** | Speeds up data downloads; **keep it private** (not in reports or source control) |

### The scan

**Target:** **OWASP WebGoat**, an intentionally vulnerable training app (only the local project folder, **not** a penetration test of a running app). Tool: Dependency-Check **13.0.0** on Windows.

`dependency-check.bat --project "WebGoat" --scan "C:\...\WebGoat-main" --out "C:\reports" --format HTML --noupdate`

`--project` labels the scan · `--scan` = the folder to analyze · `--out` = where the report goes · `--format HTML` = a browser report · `--noupdate` = **use cached data, skip the update** (so refresh the data separately first).

### Findings (Q93)

| Result | Value |
|---|---|
| Dependencies scanned | 97 (94 unique) |
| **Vulnerable dependencies** | **9** |
| Vulnerabilities found | **45** |
| Suppressed | 0 |

Vulnerable libraries included **Bootstrap 3.1.1**, several **jQuery** and **jQuery UI** versions, and **Underscore 1.10.2 (High)**. Example: **CVE-2016-7103**, jQuery UI **XSS**, CVSS **6.1 = Medium**. Guide answer: **the project included library versions associated with known security vulnerabilities.**

| CVSS severity | Score |
|---|---|
| Critical | 9.0–10.0 |
| High | 7.0–8.9 |
| Medium | 4.0–6.9 |
| Low | 0.1–3.9 |

### Interpreting a finding (Q95–96)

- **A finding is not proof of an attack (Q95):** **it identifies a vulnerability match that needs investigation.** Check the affected version, whether the vulnerable code is **reachable**, the configuration, exploitability and patch availability; watch for **false positives**.
- **After confirming (Q96):** **update the affected dependency to a fixed version, then scan again to check the correction.**
- Good practice: confirm the scan path, record the tool version and options, keep data fresh.

## 18. Team 6: Deepfakes (Q97–101)

**Deepfakes** are **images, videos or audio generated or manipulated with AI** so that someone appears to say or do something they never did. AI analyzes faces, voices or movements; machine-learning models generate or modify the media.

**Common types:** face swapping, voice cloning, facial reenactment, AI-generated videos.

### Why they are a security threat (Q98)

**They can impersonate a trusted person and make a deceptive request appear convincing.**

| Threat | Example |
|---|---|
| Financial fraud | A fake executive video or voice orders a money transfer |
| Social engineering | A fake voice or video builds trust to get confidential information |
| Misinformation | Manipulated videos and false statements spread |
| Impersonation | Damaging someone's identity or reputation |

This is the same **social engineering** from week 3, made more convincing (compare the Hong Kong deepfake meeting case).

### The demonstration (Q97)

**Deep-Live-Cam** is an open-source AI face-swapping application (images, videos and **real-time webcam**). Guide answer: **AI face swapping that placed a source face into the target webcam output.**

- **Setup:** Python 3.12.10, a virtual environment, the required libraries, and two models in the `models` folder: **inswapper_128_fp16.onnx** (the face swap) and **gfpgan-1024.onnx** (face enhancement).
- **Process:** `Source face (features extracted) → Target media → AI processing (map, blend, align movement and lighting) → Realistic output`
- Real-time performance shown: about **36 ms latency, 28.7 FPS**.

### Detection (Q99–100)

- The team uploaded their webcam output to **F-Secure**, which **classified the face-swapped example as a deepfake** with a score of **91/100**. Deep-Live-Cam itself does **not** detect deepfakes.
- **Can a detector guarantee a video is genuine (Q100)?** **No. Detector results need review and independent verification.** Limits: attackers adapt, training datasets can be biased or incomplete, **false positives** hurt trust, **no detector is 100% reliable**.

### Prevention and verification (Q101)

Verify authenticity (multi-layer detection + human review) · protect privacy · strengthen safeguards (access controls, training, oversight) · use AI responsibly · **obtain consent**.

**Sensitive request in a video call:** **confirm the exact request through a separate, known contact route before acting** (e.g. call back on a number you already have). *"Seeing is no longer believing. Verify before you trust."*

## Commonly Confused Pairs

| Pair | Difference |
|---|---|
| Threat vs vulnerability | Threat = cause of harm; vulnerability = the weakness it exploits |
| Identification / authentication / authorization | Claim / proof / permission |
| Virus vs worm | Virus needs a user to run an infected file; worm spreads by itself |
| Switch vs router | Switch = inside a LAN; router = between networks |
| TCP vs UDP | Reliable + handshake vs datagrams, no handshake |
| IDS vs IPS | Detects and alerts vs can also block |
| False positive vs false negative | Alert on harmless activity vs no alert on harmful activity |
| Encoding vs encryption | No secret, anyone can decode vs needs a key |
| Disassembler vs decompiler | Assembly vs C-like pseudocode |
| Nmap vs Burp vs Wireshark | Is the port reachable? vs what do the web messages say? vs what packets crossed the network? |
| Open port vs vulnerable service | Accepts connections vs an actual weakness (needs assessment) |
| Hidden link vs access control | Hiding a link does not stop a direct request |
| 404 vs server down | 404 is an HTTP answer from a running server |
| Mailpit received vs delivered | A local test inbox, not Gmail delivery |
| Clicked link vs stolen password | A click proves a request, not credential theft |
| CVE match vs exploit | A match needs investigation; it is not proof of an attack |
| Detector verdict vs truth | Needs review and independent verification |

## Most Important for the Exam

1. **CIA:** confidentiality = only authorized people; integrity = no improper change; availability = usable when needed. **Defense in depth**: several layers, so one failure is not fatal.
2. **Asset / threat / vulnerability / control / risk**; **risk = likelihood × impact** (3 × 3 = 9 = High).
3. **Phishing family:** spear (targeted), smishing (SMS), vishing (voice). Response: **pause → verify through a separate trusted route → report**.
4. **Identification / authentication / authorization**; **MFA = different factor types** (know + have); **credential stuffing** = reused leaked pairs; **least privilege**.
5. **Virus vs worm vs Trojan vs ransomware vs keylogger**; tested backups for ransomware; if infected: stop, report to IT, follow instructions.
6. **IP = interface, port = service, DNS = name → address**; switch vs router; TCP vs UDP; **HTTPS = TLS encryption + server identity checks**.
7. **Firewall = rules; IDS alerts, IPS blocks; segmentation = separated groups with controlled traffic; WPA3-Personal preferred.**
8. **Ethical hacking needs permission and scope.** A tool collects evidence about one part; compare **before and after**; no single tool proves a system secure.
9. **Nmap:** `-sT -Pn -p 8000`; closed → open after the server starts; **Nmap tests, the server opens**; open ≠ insecure.
10. **Website exposure:** the private file sat in the published folder; a hidden link is not protection; fix = publish only the `safe` folder; proof = **404 for the private file, 200 for the homepage**.
11. **Burp:** Proxy/history inspects, **Intercept pauses**, **Repeater edits and resends**; Burp verified the fix but did not make it.
12. **Gophish + Mailpit:** simulation + local inbox; fictional recipients; a click proves a request to the tracked link, **not** a stolen password; Mailpit is not Gmail.
13. **Team tools in one line each:** Wireshark = capture and examine packets (filters hide but don't delete; HTTPS content unreadable); Aircrack-ng = audit authorized Wi-Fi (handshake + wordlist; long passphrases win); CyberChef = transform and decode data; Ghidra = understand compiled code (pseudocode is approximate; opening ≠ malware); Dependency-Check = known vulnerabilities in dependencies (match ≠ attack; update and rescan); deepfakes = convincing impersonation (detectors aren't guarantees; verify through a known route).
