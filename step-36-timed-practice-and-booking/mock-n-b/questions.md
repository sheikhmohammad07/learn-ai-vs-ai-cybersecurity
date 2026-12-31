# PCCD-F Paper N, Mock B, Version 2: questions

100 questions, 120 minutes, no notes, no searching the internet and no help from an AI. One right answer each. This paper mirrors the domains and weights of CCNA 200-301 v2.0; it is Panaversity's own practice, not the vendor's exam, and no question comes from a real exam. Sit it on [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-b.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-n-b/my-answers.md`, one line per question like `12. B` under a `Started:` and a `Finished:` line ([step 36](../README.md) shows the form), and score them with your scorer. Don't open `answers.md` until you've finished.

Half of the questions, 50, are on fourteen shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 30 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

> 🤖 Claude-written for the bootcamp. No person has checked the keys yet: if one looks wrong after your sitting, check the source it names and raise an issue.

#### Case 1: More rooms at the shipyard

> A shipyard in Rijeka has the address block 172.20.64.0/21. The site router has an address in every subnet, always the first one. Proxy ARP is off on it. The IT team keeps the plan below.
>
> New welding robots need a subnet of their own. There are 100 robots now, and 40 more come in spring.
>
> ```text
> Subnet             Use
> 172.20.64.0/23     offices (DHCP gives 64.10 to 64.250)
> 172.20.66.0/25     cranes
> 172.20.66.128/26   cameras
> 172.20.67.0/24     phones
> all the rest       free
> ```
>
> **Constraints**
>
> 1. Head office lets in only addresses from the site's block, and that rule can't change this year.
> 2. A subnet gets its final size on the first day. Nothing is renumbered later, and subnets never overlap.

**1.** Which subnet should the robots get? *Choose one.*

- **A.** 172.20.72.0/24
- **B.** 172.20.67.128/25
- **C.** 172.20.68.0/25
- **D.** 172.20.68.0/24

**2.** A new camera can reach the offices, but not a crane controller at 172.20.66.20. The other cameras reach both. Its settings are:

```text
IP address        172.20.66.150
Subnet mask       255.255.255.0
Default gateway   172.20.66.129
```

Which setting brings the camera into line with the plan? *Choose one.*

- **A.** Mask 255.255.255.192
- **B.** Gateway 172.20.66.1
- **C.** Address 172.20.66.30
- **D.** Mask 255.255.255.128

**3.** An office printer needs a fixed address, set by hand on the printer. Which one can it have? *Choose one.*

- **A.** 172.20.65.255
- **B.** 172.20.64.1
- **C.** 172.20.64.255
- **D.** 172.20.64.200

#### Single questions

**4.** A theatre in Dakar runs its booking page in a container on host 192.168.40.5. The page opens on the host itself, but not from the office PCs:

```text
Container port     80/tcp
Published as       127.0.0.1:8080 -> 80/tcp
Host firewall      8080/tcp allowed from the office
Ping from office   192.168.40.5 answers
```

What should the team do? *Choose one.*

- **A.** Let the page listen on 8080 inside
- **B.** Publish the port on 192.168.40.5
- **C.** Move the office PCs to this subnet
- **D.** Open port 80 in the host's firewall

**5.** In a clinic in Termez, R1 took the gateway role back at noon, in the middle of a video consultation. It must not do that again. The team looks at VRRP:

```text
Router  Own address   Priority  Virtual address  Preempt
R1      10.6.0.1      255       10.6.0.1         yes
R2      10.6.0.2      100       10.6.0.1         yes
```

Which change is needed first? *Choose one.*

- **A.** A priority of 90 on R1, with the same addresses
- **B.** A longer advertisement time on both routers
- **C.** No preempt on R1, with the same addresses
- **D.** A virtual address that neither router has

**6.** On all PCs of a travel office in Osijek, no web page opens by name. The office's own DNS server has the address 10.8.0.53. On one PC:

```text
DNS server (by DHCP)       10.8.0.53
ping 10.8.0.53             replies, 1 ms
nslookup www.example.com   request to 10.8.0.53 timed out
http://203.0.113.10        page opens
```

Where should the team look next? *Choose one.*

- **A.** At the DNS address that DHCP gives
- **B.** At the DNS service on 10.8.0.53
- **C.** At the default gateway of the PCs
- **D.** At the cable of the DNS server

**7.** A film studio in Guadalajara reaches 10.3.7.0/24 by OSPF. Only the traffic for the render server 10.3.7.20 must now go over a second link, 10.9.9.2. The editor's computer has 10.3.7.21. Which static route is right? *Choose one.*

- **A.** 10.3.7.0 255.255.255.0 10.9.9.2 120
- **B.** 10.3.7.20 255.255.255.252 10.9.9.2
- **C.** 10.3.7.20 255.255.255.255 10.9.9.2
- **D.** 10.3.7.0 255.255.255.0 10.9.9.2

#### Case 2: Dairy sites around one hub

> A dairy company near Selfoss joins its sites through one router, HUB. Part of its routing table is shown below. RIP is still used at one old site.
>
> Router WEST is the next hop 10.255.0.2. Its sites use 10.40.0.0 to 10.40.15.255. WEST knows only its own networks and has one default route, to HUB.
>
> ```text
> S    10.40.0.0/16   [1/0]    via 10.255.0.2
> S    10.40.16.0/20  [1/0]    via 10.255.0.6
> O    10.40.24.0/22  [110/20] via 10.255.0.10
> R    10.40.26.0/23  [120/3]  via 10.255.0.14
> S*   0.0.0.0/0      [1/0]    via 203.0.113.1
> ```
>
> **Constraints**
>
> 1. When a link breaks, the ports at both ends go down.
> 2. A firewall at HUB must check all traffic between the sites and the internet, as long as HUB can be reached.
> 3. A backup path must stay unused while the main path works.

**8.** HUB receives a packet for 10.40.26.200. Which next hop does it use? *Choose one.*

- **A.** 10.255.0.14
- **B.** 10.255.0.6
- **C.** 10.255.0.10
- **D.** 10.255.0.2

**9.** A lorry firm joins with its own router. It needs one route, by way of HUB, to all networks behind 10.255.0.6, 10.255.0.10 and 10.255.0.14. It may not include any other site. Which route is it? *Choose one.*

- **A.** 10.40.0.0 255.255.224.0
- **B.** 10.40.16.0 255.255.248.0
- **C.** 10.40.24.0 255.255.252.0
- **D.** 10.40.16.0 255.255.240.0

**10.** The old site behind 10.255.0.14 gets a mobile link as its backup. By OSPF, the mobile router announces 10.40.26.0/23 to HUB, with a cost of 500. What must be set on HUB? *Choose one.*

- **A.** A cost of 5000 for the mobile link
- **B.** Nothing, as the old metric is lower
- **C.** A distance of 115 for the old line
- **D.** A distance of 105 for the old line

**11.** WEST gets an internet line of its own, with the next hop 198.51.100.1. Which routes should WEST have then? *Choose one.*

- **A.** Default to the new line, and 10.40.0.0/16 to HUB
- **B.** Default to HUB, second default to the new line with distance 250
- **C.** Default to the new line, second default to HUB with distance 250
- **D.** Default to HUB, second default to the new line with distance 1

#### Single questions

**12.** A printing house in Tashkent builds its switch settings from NetBox with a nightly playbook. This afternoon the check shows:

```text
NetBox      SW-3 Gi1/0/7   VLAN 20
Switch      SW-3 Gi1/0/7   VLAN 30

Ticket 812  Sunday, approved by the network lead:
            "The press on Gi1/0/7 moves to VLAN 30 for good."
Ticket 812  Status: closed, NetBox not updated
```

What should be done before tonight? *Choose one.*

- **A.** Leave SW-3 out of the nightly playbook
- **B.** Set the port to VLAN 30 in NetBox
- **C.** Set the port to VLAN 20 on the switch
- **D.** Run the nightly playbook now for SW-3

**13.** A TV studio in Dhaka wants every access switch to survive the loss of one core switch. Nobody has changed the design. The drawing shows ACC-4 joined to CORE-1 and to CORE-2. The switch shows:

```text
ACC-4# show cdp neighbors
Device ID   Local Intrfce   Platform   Port ID
CORE-1      Gig 1/0/1       C9500      Gig 1/0/10
CORE-1      Gig 1/0/2       C9500      Gig 1/0/11
```

What should the team do? *Choose one.*

- **A.** Move the cable of Gi1/0/2 to CORE-2
- **B.** Turn on LLDP on CORE-2, and look again
- **C.** Correct the drawing to show CORE-1 twice
- **D.** Turn on CDP on ACC-4, and look again

**14.** A hotel group in Merida has two internet exits, in Merida and Cancun. Each exit router has a static default route, which goes when its internet port fails. All hotels learn routes by OSPF and must always use an exit that works. What belongs in OSPF on both exit routers? *Choose one.*

- **A.** default-information originate
- **B.** default-information originate always
- **C.** passive-interface default
- **D.** redistribute static subnets

**15.** Users at a theatre in Sisak can't reach a server at 10.60.1.8. A traceroute shows:

```text
1   10.4.0.1     1 msec
2   10.4.9.2     3 msec
3   10.4.9.1     3 msec
4   10.4.9.2     5 msec
5   10.4.9.1     5 msec
6   10.4.9.2     7 msec
```

What should be compared or checked first? *Choose one.*

- **A.** The firewall on the server itself
- **B.** The access lists on the router that has 10.4.9.2
- **C.** The routes of the two routers at 10.4.9.0/30
- **D.** The cable between the two routers

#### Case 3: Conference week by the sea

> A hotel in Saly has one large conference hall with four access points (APs). All four hear each other well. In 5 GHz, each uses a channel 80 MHz wide. Ship radar works in the bay all day, so the hotel stays off the channels that must give way to radar.
>
> This week the hall is full. Signals are strong, but every 5 GHz channel is busy for 80 percent of the time.
>
> ```text
> WLAN     Radio   Security
> guests   5 GHz   WPA2
> tills    5 GHz   WPA2
> Lobby, 2.4 GHz, networks of the neighbours:
>   channel  1   -58 dBm   busy  5 percent of the time
>   channel  6   -79 dBm   busy 65 percent of the time
>   channel 11   -70 dBm   busy 40 percent of the time
> Room 214, 5 GHz: signal -73 dBm, noise -90 dBm
> ```
>
> **Constraints**
>
> 1. In 5 GHz, the hotel uses only channels 36 to 48 and 149 to 161. That makes eight channels of 20 MHz.
> 2. The new card readers can use both bands, but they join only with WPA3. The tablets at the tills know only WPA2, and stay in use.
> 3. The hotel's Wi-Fi phones need a signal of -70 dBm or better, and at least 20 dB between signal and noise.

**16.** Which 5 GHz channels on the APs give the visitors in the hall the most speed? *Choose one.*

- **A.** 40 MHz wide
- **B.** 20 MHz wide
- **C.** 160 MHz wide
- **D.** 80 MHz, more power

**17.** The new card readers can't join the tills network. What should the team change in it? *Choose one.*

- **A.** Its radios, to 2.4 and 5 GHz
- **B.** Its security, to WPA3 only
- **C.** Its key, to one with letters only
- **D.** Its security, to WPA2 and WPA3

**18.** The lobby gets one new 2.4 GHz AP, and the neighbours won't change their networks. Which channel should it use? *Choose one.*

- **A.** Channel 11
- **B.** Channel 6
- **C.** Channel 1
- **D.** Channel 3

**19.** Calls on the hotel's Wi-Fi phones break up in room 214. What should the team try first? *Choose one.*

- **A.** Give the phones a wider channel
- **B.** Look for a source of noise
- **C.** Raise the AP's power by 3 dB
- **D.** Turn off the AP next door

#### Single questions

**20.** PCs in 10.7.1.0/24, on R1's port Gi0/1, can't reach a server behind R2. They can ping 10.7.1.1 on R1, but not 10.7.2.1, R1's other address. On R1:

```text
ping 10.7.3.20                    !!!!!
ping 10.7.3.20 source Gi0/1       !!!!!
show ip route 10.7.3.20
  via 10.7.2.2, GigabitEthernet0/0
```

What should be checked next? *Choose one.*

- **A.** R1's route to 10.7.3.0/24
- **B.** R2's route to 10.7.1.0/24
- **C.** The gateway set on the server
- **D.** The gateway set on the PCs

**21.** A pumping station in Karlovac will cut the power of a rack, once its switch SW-7 has been shut down. All switches send CDP every 60 seconds, and each entry starts at a hold time of 180. The core shows:

```text
Device ID   Local Intrfce   Holdtme   Platform
SW-5        Gig 1/0/5       171       C9200
SW-6        Gig 1/0/6       134       C9200
SW-7        Gig 1/0/7       31        C9200
```

What does the line for SW-7 tell the team? *Choose one.*

- **A.** The core heard its last message 31 seconds ago
- **B.** The switch is still running, as it is in the list
- **C.** The core will hear its next message in 31 seconds
- **D.** The core has heard nothing from it for over two minutes

**22.** A sugar company in Veracruz adds a new office network, 10.1.6.0/24, at site A. The IPsec tunnel to site B works for 10.1.5.0/24, but not for the new network:

```text
A, traffic to encrypt   permit 10.1.5.0/24 to 10.2.0.0/16
                        permit 10.1.6.0/24 to 10.2.0.0/16
A, traffic for PAT      deny   10.1.0.0/16 to 10.2.0.0/16
                        permit 10.1.0.0/16 to any

B, traffic to encrypt   permit 10.2.0.0/16 to 10.1.5.0/24
B, traffic for PAT      deny   10.2.0.0/16 to 10.1.0.0/16
                        permit 10.2.0.0/16 to any
```

What is missing? *Choose one.*

- **A.** On A, no PAT from 10.1.6.0/24 to 10.2.0.0/16
- **B.** On B, encryption from 10.2.0.0/16 to 10.1.6.0/24
- **C.** On B, encryption from 10.1.6.0/24 to 10.2.0.0/16
- **D.** On both, a new key for the network 10.1.6.0/24

#### Case 4: Depots on a shared segment

> A bus company in Oaxaca has four routers on one provider Ethernet, in OSPF area 0. All have 1 Gbps ports there. R1 and R2 have run since January. R4 joined last week.
>
> R1 and R2 also reach each other over fibre through a fifth router, R5. Both fibre links are 10 Gbps. All costs come from the default reference bandwidth of 100 Mbps.
>
> ```text
> Router  Router ID  Priority  Role now
> R1      10.0.0.1   1         BDR
> R2      10.0.0.2   1         DR
> R3      10.0.0.3   0         DROTHER
> R4      10.0.0.4   1         DROTHER
> ```
>
> **Constraints**
>
> 1. When all routers start together after a power cut, R1 and R2 must become DR and BDR. If one of them stays off, R4 must stand in as BDR.
> 2. Traffic between R1 and R2 should use the fibre alone, and the Ethernet only as a backup.
> 3. R5's ports can't carry packets above 1500 bytes.

**23.** Today, R2 alone is restarted and is back after ten minutes. What are the roles then? *Choose one.*

- **A.** R1 is DR, and R4 is BDR
- **B.** R4 is DR, and R2 is BDR
- **C.** R2 is DR, and R1 is BDR
- **D.** R4 is DR, and R1 is BDR

**24.** Which change meets the rule for power cuts? *Choose one.*

- **A.** Router ID 10.0.0.9 on R2
- **B.** Priority 200 on R1, R2
- **C.** Passive OSPF port on R4
- **D.** Priority 0 on R4

**25.** After work on the fibre, R1 shows this:

```text
R1# show ip ospf neighbor
Neighbor ID  Pri  State      Dead Time  Interface
10.0.0.5     0    EXSTART/-  00:00:33   Te0/1/0

R1 Te0/1/0:  MTU 9000, area 0, hello 10, dead 40, POINT_TO_POINT
R5 Te0/0/0:  MTU 1500, area 0, hello 10, dead 40, POINT_TO_POINT
```

What should the team change? *Choose one.*

- **A.** R1's port to an MTU of 1500
- **B.** Both ports to ignore the MTU in OSPF
- **C.** R5's port to an MTU of 9000
- **D.** Both ports to the network type broadcast

**26.** With all links up, R1 sends its traffic for R2 over the Ethernet. Which change follows the rule on the fibre? *Choose one.*

- **A.** A reference bandwidth of 10,000 Mbps on all routers
- **B.** A reference bandwidth of 10,000 Mbps on R5 only
- **C.** A reference bandwidth of 1,000 Mbps on all routers
- **D.** An OSPF cost of 2 on the Ethernet ports of R1 and R2

#### Single questions

**27.** A geothermal plant in Husavik adds an IPv6 route on an Ethernet port, Gi0/0/1. Two routers share that segment. The right one has only the link-local address fe80::2. Which route should be entered? *Choose one.*

- **A.** 2001:db8:50::/48 fe80::2 200
- **B.** 2001:db8:50::/48 Gi0/0/1
- **C.** 2001:db8:50::/48 fe80::2
- **D.** 2001:db8:50::/48 Gi0/0/1 fe80::2

**28.** A paper mill in Orizaba set port descriptions with this play. They showed up on every switch. After a power cut, they were gone:

```text
- hosts: mill_switches
  tasks:
    - cisco.ios.ios_config:
        parents: interface GigabitEthernet1/0/7
        lines:
          - description packing line
        backup: true
```

What should be added to the task? *Choose one.*

- **A.** match: strict
- **B.** diff_against: startup
- **C.** save_when: modified
- **D.** diff_ignore_lines: ntp

**29.** In a cannery in Ensenada, a port has storm control for broadcasts with the default action. It rises at 20 percent and falls at 10 percent. The arriving broadcasts are measured each second:

```text
10:00:01   14 percent
10:00:02   26 percent
10:00:03   18 percent
10:00:04   12 percent
10:00:05    8 percent
10:00:06   15 percent
```

After which reading does the port forward broadcasts again? *Choose one.*

- **A.** 10:00:03
- **B.** 10:00:05
- **C.** None of these
- **D.** 10:00:04

**30.** A newspaper in Rajshahi has label printers on two floors, with a router between the floors. PCs on both floors hold the printers' IPv6 addresses, typed in by hand. The provider's prefix changes every year. The printers never need the internet. From which prefix should they get their addresses? *Choose one.*

- **A.** fe80::/64, which is the same on each floor
- **B.** ff05::/16, which reaches both of the floors
- **C.** The provider's prefix, with a /64 for each floor
- **D.** fd3c:91ab:52e0::/48, with a /64 for each floor

#### Case 5: The reading room

> A university in Sylhet gives out addresses from router R1, at 10.1.1.1. The library is behind the Layer 3 switch SW2, which routes between its VLANs. VLAN 30 is the reading room, and the staff have a VLAN of their own.
>
> From ten until four, about 300 visitors are in the reading room at the same time. Most of them stay all day.
>
> ```text
> R1:  ip dhcp excluded-address 10.30.0.1 10.30.0.20
>      ip dhcp pool READING
>        network 10.30.0.0 255.255.255.0
>        default-router 10.30.0.254
>        dns-server 10.1.1.53
>        lease 0 1
> SW2: interface Vlan30
>        ip address 10.30.0.1 255.255.255.0
>        ip helper-address 10.1.1.1
> ```
>
> **Constraints**
>
> 1. R1 is the only DHCP server that the university allows.
> 2. Addresses 10.30.0.2 to 10.30.0.20 are kept for printers and other fixed devices. The door display is one of them. It always sends a client identifier, and its reservation on R1 has its correct hardware address.
> 3. The leases in the pool are for one hour. The network 10.30.1.0/24 is not used by anybody.

**31.** From about eleven, new visitors get no address, though there are free seats. What solves this? *Choose one.*

- **A.** Let the pool use the excluded range too
- **B.** Clear all of the leases every night
- **C.** Give the room and its pool a /23
- **D.** Set the leases to ten minutes

**32.** Visitors who get an address from R1 can print in the room, but no website opens. Which line should be corrected on R1? *Choose one.*

- **A.** The excluded-address line
- **B.** The dns-server line
- **C.** The network line
- **D.** The default-router line

**33.** The pool on R1 is correct now. A laptop that was brought in today can open no website. It shows:

```text
IPv4 address      10.30.0.140
Default gateway   10.30.0.9
DNS server        10.1.1.53
DHCP server       10.30.0.9
```

What should the team do next? *Choose one.*

- **A.** Exclude 10.30.0.140 from the pool
- **B.** Renew the laptop's address, then test
- **C.** Trace 10.30.0.9 to its switch port
- **D.** Set the laptop's gateway by hand

**34.** The door display should always get 10.30.0.15 from R1, but it gets an address of the pool. What should be changed? *Choose one.*

- **A.** The excluded range, to leave out .15
- **B.** The helper address, to 10.30.0.15
- **C.** The hardware address in the reservation
- **D.** The kind of ID in the reservation

#### Single questions

**35.** A bakery chain in Queretaro has 300 shops with internet and no IT staff there. All get the same Wi-Fi rules and are watched on one screen. By its own policy, no management data may be held by another company. Which approach fits? *Choose one.*

- **A.** A management service in the cloud of the maker
- **B.** A controller in the chain's own data centre
- **C.** A standalone setup on each shop's devices
- **D.** A script that sends commands to each shop

**36.** A new camera at a stadium in Bogura stays dark. The switch has 180 W of its power budget left. It shows for the port:

```text
Port setting           power inline auto max 7000 (milliwatts)
Device found           IEEE class 3 (up to 15.4 W)
Power given            0.0 W
Other cameras here     class 2, all work
```

What should be changed? *Choose one.*

- **A.** The limit that is set on this port
- **B.** The switch's power supply, for a larger one
- **C.** The camera's cable, for a shorter one
- **D.** The port's mode, to static with the same limit

**37.** A water company in Colima sorts syslog by facility and severity. The number in brackets is facility x 8 + severity. The facility local6 is 22, and local7 is 23. A message begins with <179>. The rules are:

```text
local7, severity 0 to 3   page the engineer
local7, severity 4 to 7   store only
local6, severity 0 to 3   open a ticket
local6, severity 4 to 7   show on the wall screen
```

What should happen with this message? *Choose one.*

- **A.** Store it only
- **B.** Open a ticket
- **C.** Page the engineer
- **D.** Show on the screen

#### Case 6: Two gateways at the mill

> A silk mill in Margilan has two switches, A and B, which act as gateways with HSRP. On VLAN 10, A has priority 110 and B has 100, and both have preempt. A tracks its uplink, and a failure there takes 5 off its priority.
>
> Each switch learns its routes from OSPF over its own uplink. After a restart, A needs about 80 seconds before it has all of them. The link between A and B carries all VLANs. On VLAN 20, both have the same inbound access list, which permits only HTTPS and DNS.
>
> **Constraints**
>
> 1. While everything works, A must be active for VLAN 10. After a restart, it must have the role back within three minutes.
> 2. When A's uplink fails, B must take over within seconds.
> 3. Until 1 March, nobody may change A. B can be changed at any time.

**38.** In January the team tests a failure of A's uplink, and A stays active. What should it change now? *Choose one.*

- **A.** A's tracking value to 20
- **B.** B's priority to 108
- **C.** B's priority to 104
- **D.** B's priority to 112

**39.** VLAN 20 gets its own HSRP group. Its computers have trouble with their gateway, while VLAN 10 works well:

```text
A# show standby brief
Interface  Grp  Pri  P  State   Active  Standby  Virtual IP
Vl20       20   100  P  Active  local   unknown  10.8.2.1

B# show standby brief
Vl20       20   100  P  Active  local   unknown  10.8.2.1
```

What should the team do? *Choose one.*

- **A.** Let VLAN 20 through the link between A and B
- **B.** Give A a higher priority than B on VLAN 20
- **C.** Give both the same group number on VLAN 20
- **D.** Let HSRP hellos through the access list

**40.** In April, A gets a delay before it takes its role back after a restart. Until now it did so at once, and VLAN 10 could reach nothing outside. Which delay fits? *Choose one.*

- **A.** 60 seconds
- **B.** 120 seconds
- **C.** 30 seconds
- **D.** 240 seconds

#### Single questions

**41.** A chain of bakeries in Croatia has 70 shops. Each shop will get an IPv6 /60 of its own, for its subnets. The provider asks how large a block the chain needs, and wants the smallest one that is enough. What should the team ask for? *Choose one.*

- **A.** A /54
- **B.** A /56
- **C.** A /53
- **D.** A /48

**42.** A bank's branch in Nukus opens tickets.example slowly. Partners reach the same site over IPv6 only. The team tests:

```text
tickets.example   A      192.0.2.10
tickets.example   AAAA   2001:db8:5::10

Server's own addresses:  192.0.2.10 and 2001:db8:5::a0
ping 192.0.2.10          success
ping 2001:db8:5::10      no reply
ping 2001:db8:5::a0      success
```

What should be changed? *Choose one.*

- **A.** The A record, by deleting it
- **B.** The value of the A record
- **C.** The AAAA record, by deleting it
- **D.** The value of the AAAA record

**43.** A copper mine near Almalyk tests its backup. The main link, Se0/1/0, is down:

```text
ip route 172.31.10.0 255.255.255.0 10.10.10.2
ip route 172.31.10.0 255.255.255.0 10.20.20.2 250
ip route 10.0.0.0 255.0.0.0 192.168.10.2     ! to the offices, in use
! Se0/1/0 has 10.10.10.1/30 when it is up

show ip route:  S 172.31.10.0/24 [1/0] via 10.10.10.2
```

The mine's pumps at 172.31.10.0/24 can't be reached. What should be changed? *Choose one.*

- **A.** Raise the main route's distance to 5
- **B.** Lower the backup's distance to 1
- **C.** Delete the route for 10.0.0.0/8
- **D.** Name Se0/1/0 in the main route

#### Case 7: A new prefix on air

> A radio station in Split gets the IPv6 prefix 2001:db8:70:a0::/61 from its provider. The studio uses 2001:db8:70:a0::/64, the offices use 2001:db8:70:a1::/64, and the guests use 2001:db8:70:a2::/64. Other parts of the prefix are free.
>
> The audio encoders in the studio form their interface ID from their MAC address, by modified EUI-64. All other devices make up a random interface ID. There is no DHCPv6 server, and the station doesn't want one.
>
> ```text
> Encoder   MAC address
> E1        021b.2c4d.5e6f
> E2        001b.2c4d.5e6f
> E3        001b.2c4d.5e6d
> E4        021b.2cff.fe4d
> ```
>
> **Constraints**
>
> 1. Every device forms its own address from the prefix that the router advertises.
> 2. A subnet that is in use keeps its prefix and its length.

**44.** A new newsroom needs a subnet of its own. Which prefix fits? *Choose one.*

- **A.** 2001:db8:70:a2::/64
- **B.** 2001:db8:70:9f::/64
- **C.** 2001:db8:70:a6::/64
- **D.** 2001:db8:70:a9::/64

**45.** One encoder floods the network. Its address is 2001:db8:70:a0:21b:2cff:fe4d:5e6f. Which one is it? *Choose one.*

- **A.** E2
- **B.** E1
- **C.** E3
- **D.** E4

**46.** The office PCs have only addresses that start with fe80. A capture on one of them shows:

```text
ICMPv6 Router Advertisement from fe80::1
  Managed flag: 1    Other flag: 1
  Router lifetime: 1800
  Prefix: 2001:db8:70:a1::/64
    On-link flag: 1    Autonomous flag: 0
```

What should be changed on the router's office interface? *Choose one.*

- **A.** The prefix flag, to autonomous
- **B.** The relay for DHCPv6, to a server
- **C.** The router lifetime, to a longer one
- **D.** The prefix, to the station's full /61

#### Single questions

**47.** An engineer at a zoo in Leon has a Cisco switch with IOS XE. They ask an AI model for an access list:

```text
Prompt:  You are a senior network engineer. Write an access list for my
         switch: 10.5.1.0/24 may reach 10.5.9.5 on TCP 443, nothing else.
         Answer with the commands only.

Answer:  ip access-list WEB
           10 permit tcp 10.5.1.0/24 10.5.9.5/32 eq 443

Switch:  % Invalid input detected
```

What should the next prompt add? *Choose one.*

- **A.** The purpose of the new access list
- **B.** The format that the answer should have
- **C.** The operating system of the switch
- **D.** A role as a security expert

**48.** A weather service in Isafjordur builds a network with IPv6 only. On one router, OSPFv3 is enabled on Gi0/0/0, which is up and has only a link-local address. The process doesn't start. The router has no IPv4 address at all. What should be added? *Choose one.*

- **A.** A router ID in the OSPFv3 process
- **B.** An OSPFv3 network statement for Gi0/0/0
- **C.** A global IPv6 address on Gi0/0/0
- **D.** A loopback interface with an IPv6 address

**49.** A library in Saint-Louis has six APs. Each hands the Wi-Fi traffic to its own switch port, in VLAN 25. Laptops at five APs work. At AP 6, a laptop shows:

```text
09:14:02  associated, WPA2 key accepted
09:14:03  DHCP discover sent, no offer
09:14:19  DHCP discover sent, no offer
09:14:40  address 169.254.77.8
```

What should be checked first? *Choose one.*

- **A.** The Wi-Fi key that is stored in AP 6
- **B.** The radio channel that AP 6 uses
- **C.** The free addresses in the VLAN 25 pool
- **D.** The VLANs on AP 6's switch port

**50.** A hospital in Reykjavik wants to copy router configurations with SCP. The account copier can log in by SSH, but each copy is refused:

```text
aaa new-model
aaa authentication login default local
username copier privilege 15 secret 9 <hidden>
ip ssh version 2
ip scp server enable
```

What is missing? *Choose one.*

- **A.** aaa authentication enable default local
- **B.** aaa accounting exec default start-stop
- **C.** crypto key generate rsa modulus 2048
- **D.** aaa authorization exec default local

#### Case 8: Guests at the coffee roaster

> A coffee roaster in Xalapa has one IOS XE router. Its LAN networks are office 10.20.10.0/24, tills 10.20.20.0/24, guests 10.20.30.0/24 and servers 10.20.40.0/24. The outside port has 203.0.113.10. The list GUEST-IN is applied inbound on the guest interface. A new list, SHOP, will be applied outbound on the server interface, Gi0/0/1.40.
>
> ```text
> Gi0/0/0      ip nat outside
> Gi0/0/1.10   ip nat inside      ! same on .20, .30 and .40
> access-list 5 permit 10.20.10.0 0.0.0.255
> access-list 5 permit 10.20.20.0 0.0.0.255
> access-list 5 permit 10.20.40.0 0.0.0.255
> ip nat inside source list 5 interface Gi0/0/0 overload
> ip nat inside source static tcp 10.20.40.10 443 203.0.113.10 443
> ip access-list extended GUEST-IN
>  10 permit ip 10.20.30.0 0.0.0.255 any
>  20 deny ip any 10.20.0.0 0.0.255.255
> ```
>
> **Constraints**
>
> 1. Guests use the internet, and the DNS server 10.20.40.53 on UDP port 53. They may reach nothing else inside.
> 2. The web shop on 10.20.40.10 must be open to customers on the internet, on TCP port 443.
> 3. Only the accountants, 10.20.10.96 to 10.20.10.111, may open the payroll server.

**51.** A test shows that a guest can open the login page of a till. Which change to GUEST-IN is right? *Choose one.*

- **A.** Line 10 is removed, so that line 20 is the first that matches
- **B.** Line 5 denies 10.20.0.0/16, line 7 permits DNS to 10.20.40.53
- **C.** Line 5 denies 10.20.0.0/16, and nothing else is changed
- **D.** Line 3 permits DNS to 10.20.40.53, line 5 denies 10.20.0.0/16

**52.** Guests get DNS answers but no web page loads. A capture outside shows packets with the source 10.20.30.57. What is missing? *Choose one.*

- **A.** A static translation for 10.20.30.57
- **B.** A line for the web's replies in GUEST-IN
- **C.** The command ip nat inside on port Gi0/0/1.30
- **D.** A line for 10.20.30.0/24 in access list 5

**53.** Which line in SHOP lets customers from the internet into the web shop? *Choose one.*

- **A.** permit tcp any host 203.0.113.10 eq 443
- **B.** permit tcp any host 10.20.40.10 eq 443
- **C.** permit tcp any eq 443 host 10.20.40.10
- **D.** permit tcp any eq 443 host 203.0.113.10

**54.** Which source belongs in the permit line for the payroll server? *Choose one.*

- **A.** 10.20.10.96 0.0.0.240
- **B.** 10.20.10.96 0.0.0.31
- **C.** 10.20.10.96 0.0.0.15
- **D.** 10.20.10.96 0.0.0.111

#### Single questions

**55.** A pharmacy group in Rufisque adds VLAN 30 to its Layer 3 switch. All its PCs are on another switch, behind Gi1/0/24. They can't ping their gateway. The switch shows:

```text
show ip interface brief
  Vlan10   10.3.10.1   up   up
  Vlan30   10.3.30.1   up   down
show vlan brief
  1 default, 10 SHOP, 30 PHARMACY
show interfaces trunk
  Gi1/0/24   allowed: 1,10
```

What is still to be done here? *Choose one.*

- **A.** Create VLAN 30 on the switch
- **B.** Turn on IP routing on the switch
- **C.** Allow VLAN 30 on Gi1/0/24
- **D.** Enter no shutdown on Vlan30

**56.** A museum in Zadar has one Linux server with free memory. It must also run a supplier's ticket program. The program loads its own kernel module, written for a much older kernel than the server's. The museum buys no new hardware. How should the program run? *Choose one.*

- **A.** In a virtual machine with its own system
- **B.** In a container with full rights on the server
- **C.** In a container built from the old system
- **D.** On the server itself, beside the rest

**57.** A printing firm in Cox's Bazar has three links in one LACP channel, and only two may be active. The link on port 1 of both switches runs through a wet duct, so it should be the reserve. All LACP port priorities are at their default:

```text
            SW-A     SW-B
System      4096     32768
Active now  ports 1 and 2 on both
Standby     port 3 on both
```

What should be changed? *Choose one.*

- **A.** A lower number as port 1's priority on SW-B
- **B.** A higher number as port 1's priority on SW-A
- **C.** A lower number as port 1's priority on SW-A
- **D.** A higher number as port 1's priority on SW-B

**58.** A flour mill in Kaolack joins two buildings with 2 km of single-mode fibre. The link stays down:

```text
             Building A     Building B
Module       1000BASE-LX    1000BASE-SX
Wavelength   1310 nm        850 nm
Sending      -5.0 dBm       -5.5 dBm
Receiving    -35 dBm        -34 dBm
```

What should be done? *Choose one.*

- **A.** Clean the connectors in both buildings
- **B.** Put an LX module in building B
- **C.** Swap the two strands in building B
- **D.** Put an SX module in building A

#### Case 9: Two paths across the port

> A container port in Chattogram runs Rapid PVST+ on four switches. D1 and D2 are the strong distribution switches. A1 and A2 are small access switches. Nobody has set anything for VLAN 20, so its traffic takes strange paths.
>
> ```text
> Switch  VLAN 20 priority  MAC address
> D1      32788             0050.0b00.1111
> D2      32788             0050.0a00.2222
> A1      32788             0050.0900.3333
> A2      32788             0050.0c00.4444
> Links: D1-D2 cost 2; A1-D1, A1-D2, A2-D1, A2-D2 cost 4 each
> ```
>
> **Constraints**
>
> 1. In VLAN 20, D2 should be the root. If D2 fails, D1 should take over.
> 2. New switches arrive with factory settings, and may be connected at any time.
> 3. Ports 21 to 24 of A1 lead to the crane firm's own switches. They speak spanning tree, and must never become the root.
> 4. A port that is shut down after an error stays down until a person acts.

**59.** Before anything is changed, one uplink of A2 must be unplugged for an hour. The path of A2's VLAN 20 traffic should stay as it is. Which one can go? *Choose one.*

- **A.** The link to D2, as D1 has the lower bridge ID
- **B.** Either one, as the path costs are equal
- **C.** The link to D1, as D2 has the lower bridge ID
- **D.** Neither one, as both links are forwarding

**60.** Which priorities should be set for VLAN 20? *Choose one.*

- **A.** D1 24576, D2 28672
- **B.** D2 24576, D1 left as it is
- **C.** D2 24576, D1 28672
- **D.** D2 32768, D1 36864

**61.** The planned priorities are set now. A1 should send its VLAN 20 traffic to D2 over D1, and keep its own link to D2 as a reserve. A2 stays as it is. Which cost should be set? *Choose one.*

- **A.** Cost 8 on A2's port to D2
- **B.** Cost 5 on A1's port to D2
- **C.** Cost 8 on A1's port to D1
- **D.** Cost 8 on A1's port to D2

**62.** People at one socket have had no network since this morning. The log of A1 shows:

```text
10:02:11 BPDUGUARD: Received BPDU on Gi1/0/22, disabling port
10:02:11 ERR_DISABLE: Gi1/0/22 in err-disable state
10:20:40 Gi1/0/22 changed state to up (opened by help desk)
10:20:42 BPDUGUARD: Received BPDU on Gi1/0/22, disabling port
10:20:42 ERR_DISABLE: Gi1/0/22 in err-disable state
```

What should be done, besides opening the port again? *Choose one.*

- **A.** Set root guard there, not BPDU guard
- **B.** Take away the device that sends BPDUs
- **C.** Set loop guard beside BPDU guard
- **D.** Turn on automatic recovery for the port

#### Single questions

**63.** A brewery in Tecate buys an AAA server. It will check staff on the Wi-Fi by 802.1X. It will also check each command that a contractor types on a switch, one by one. Which protocols should the devices use? *Choose one.*

- **A.** TACACS+ for the Wi-Fi and for the switches
- **B.** TACACS+ for the Wi-Fi, RADIUS for the switches
- **C.** RADIUS for the Wi-Fi and for the switches
- **D.** RADIUS for the Wi-Fi, TACACS+ for the switches

**64.** A tile maker in Khiva tests a new link between routers R1 and R2:

```text
PC 192.168.5.20, gateway 192.168.5.1 (R1)
R1  C  192.168.5.0/24   LAN
R1  C  172.16.0.0/30    to R2
R1  S  192.168.9.0/24   via 172.16.0.2
R2  C  192.168.9.0/24   LAN
R2  C  172.16.0.0/30    to R1

R1#  ping 192.168.9.7                success
PC>  ping 192.168.9.7                no reply
PC>  ping 192.168.5.1                success
```

What is missing? *Choose one.*

- **A.** A route to 172.16.0.0/30 on the PC
- **B.** A route to 192.168.5.0/24 on R2
- **C.** A route to 192.168.9.0/24 on R1
- **D.** A default gateway on 192.168.9.7

**65.** Since a law office in Sibenik uses a VPN tunnel, small pages open, but large files stop at once. From the router:

```text
ping 10.20.0.9 size 1300 df-bit     !!!!!
ping 10.20.0.9 size 1500 df-bit     M.M.M
Interface errors on the path        0
```

What should be changed? *Choose one.*

- **A.** Raise the timeout of the program for files
- **B.** Add a route back from 10.20.0.9
- **C.** Lower the TCP segment size on the tunnel
- **D.** Replace the cable to the provider

**66.** A fish market in Hafnarfjordur has a syslog server. It gets errors from the switches, but not the message %SYS-5-CONFIG_I after a change. The team wants these messages and as few others as possible. Now the switches have the line logging trap errors. What should it say? *Choose one.*

- **A.** logging trap critical
- **B.** logging trap informational
- **C.** logging trap warnings
- **D.** logging trap notifications

#### Case 10: The hostel's access switch

> A university hostel in Samarkand has one access switch. Ports 1 to 38 go to the rooms, all in VLAN 30. Each room has a small box with four sockets, so its port stays up when a device is unplugged. Port 40 feeds an access point in the common room, where 30 to 60 phones send up to 25 ARP packets a second each evening. Port 48 is the uplink to the campus network. The real router is behind it.
>
> DHCP snooping and ARP inspection work on VLAN 30. Port 48 is trusted for both.
>
> **Constraints**
>
> 1. A room may use two devices at once, and a device in use must never lose its place. When a student replaces a device, the new one must work within an hour.
> 2. Everybody gets an address by DHCP, from 10.30.0.10 to 10.30.0.199. Nobody has a fixed one.
> 3. No port except 48 may be trusted.

**67.** A student in the room on port 9 has no network. The switch shows:

```text
DHCP snooping binding table
MAC address       IP address    VLAN  Port
0811.2233.4455    10.30.0.57    30    Gi1/0/9

Log, 19:04 to 19:20, every few seconds
Invalid ARP on Gi1/0/9, vlan 30
  sender 0811.2233.4455 / 10.30.0.200
```

What should the help desk do? *Choose one.*

- **A.** Shut the port and look for an attack
- **B.** Have the computer set back to DHCP
- **C.** Clear the entry from the binding table
- **D.** Add 10.30.0.200 to an ARP access list

**68.** In the evening, Wi-Fi in the common room stops, and it comes back only when somebody turns port 40 on again. The log shows:

```text
18:31  Gi1/0/40: 22 ARP packets in 1 second, limit is 15
18:31  Gi1/0/40: arp-inspection error, port put in err-disable

Checked by the team: no false ARP on Gi1/0/40, last month or now
```

What should be changed for port 40? *Choose one.*

- **A.** Trust for ARP inspection on the port
- **B.** Automatic recovery after five minutes
- **C.** An ARP rate limit of 40 a second
- **D.** An ARP rate limit of 20 a second

**69.** The room ports get port security with a maximum of 2 addresses. What else do they need? *Choose one.*

- **A.** Aging of 30 minutes, by inactivity
- **B.** Aging of 30 minutes, by absolute time
- **C.** Sticky learning, with no aging
- **D.** A maximum of 4 addresses, with no aging

**70.** Later, some computers in the rooms have trouble with IPv6 only. One of them shows:

```text
IPv4 address      10.30.0.57       gateway 10.30.0.1
IPv6 address      2001:db8:99:1:3d7a:91c4:62e8:b05f
                  (from a router advertisement)
IPv6 gateway      fe80::a11:22ff:fe33:7788

MAC address 0811.2233.7788 is learned on port 48
Real router: fe80::1, prefix 2001:db8:30:1::/64
```

Which RA guard setting stops this at the switch? *Choose one.*

- **A.** On port 48, accept advertisements from fe80::1 only
- **B.** On port 48, accept no advertisements at all
- **C.** On ports 1 to 40, accept advertisements from fe80::1 only
- **D.** On ports 1 to 40, accept no advertisements at all

#### Single questions

**71.** A shoe maker in Savar has a new router at the same address, 10.5.0.1. All PCs work. One Linux server in the same VLAN reaches the PCs, but nothing outside. The team sees:

```text
Router    10.5.0.1       MAC 00:50:56:22:0b:02
Server    10.5.0.40/24   default via 10.5.0.1
Server's neighbour list
  10.5.0.12   00:50:56:31:7c:09   REACHABLE
  10.5.0.1    00:50:56:11:0a:01   PERMANENT
```

What should be changed? *Choose one.*

- **A.** The server's fixed entry for the router
- **B.** The server's default route to the router
- **C.** The VLAN of the server's switch port
- **D.** The router's route back to the server

**72.** A college in Fergana must keep its lab, 10.4.7.0/24, away from payroll, 10.4.50.0/24. The lab still needs the internet and the printers. One router joins all networks. The list is: deny 10.4.7.0 0.0.0.255, then permit any. Where should it be applied? *Choose one.*

- **A.** Outbound on the payroll interface
- **B.** Outbound on the internet interface
- **C.** Inbound on the payroll interface
- **D.** Inbound on the lab interface

**73.** A tile factory in Gazipur routes between VLANs 10 and 20 on one router port. PCs in VLAN 10 reach their gateway, and PCs in VLAN 20 don't. The two ends of the link show:

```text
Router   Gi0/0/0.10   dot1Q 10    10.8.10.1/24   up
         Gi0/0/0.20   dot1Q 200   10.8.20.1/24   up
Switch   Gi1/0/24     trunk, native VLAN 99
                      allowed VLANs 10,20,99
```

What should be changed? *Choose one.*

- **A.** The native VLAN of the trunk
- **B.** The mask of the subinterface
- **C.** The tag of the subinterface
- **D.** The allowed VLANs of the trunk

#### Case 11: One link out of two

> A clinic in Thies joins switches SW1 and SW2 with two gigabit links. They should work as one EtherChannel, so that work goes on when one cable fails. Both links are up at 1 Gb/s, but only Gi1/0/1 works in the channel.
>
> ```text
>              SW1                SW2
> Mode         active             active
> Trunk        both ports         both ports
> Allowed      10,20,30,99        10,20,30,99
> Native VLAN  Gi1/0/1: 99        Gi1/0/1: 99
>              Gi1/0/2: 99        Gi1/0/2: 1
> State        Gi1/0/2 suspended  Gi1/0/2 suspended
> Link choice  by IP addresses    by IP addresses
> ```
>
> **Constraints**
>
> 1. A trunk carries only VLANs that are in use on it. VLAN 30 was given up last week, and VLAN 40 for X-ray is new.
> 2. VLAN 99 is the native VLAN of every trunk.
> 3. SW1 also gets a channel to router R1. It carries VLAN 50, the subnet that joins SW1 and R1, and VLAN 10, whose gateway is on R1.
> 4. At three o'clock, sixty PCs behind R1 copy files to a store on SW2. Together they could use 2.7 Gb/s. The channel to R1 and the store's own port are fast enough for that.

**74.** What brings the second link into the channel? *Choose one.*

- **A.** A new cable between the Gi1/0/2 ports
- **B.** Native VLAN 99 on SW2's Gi1/0/2
- **C.** Native VLAN 1 on SW2's Gi1/0/1
- **D.** Mode passive on both of SW2's ports

**75.** Both links are in the channel now. Which command is right on Port-channel1, at both ends? *Choose one.*

- **A.** switchport trunk allowed vlan add 40
- **B.** switchport trunk allowed vlan add 40,50
- **C.** switchport trunk allowed vlan 40
- **D.** switchport trunk allowed vlan 10,20,40,99

**76.** Both links are in the channel now, but the copies at three o'clock are still slow. What helps most? *Choose one.*

- **A.** A standby link for the channel
- **B.** Another way to choose the link
- **C.** A third link in the channel
- **D.** Mode on for both ends

**77.** The channel to R1 is Port-channel2. SW1 needs the address 10.9.0.1/30, towards R1. Where does it go? *Choose one.*

- **A.** On both member ports
- **B.** On Port-channel2
- **C.** On interface Vlan50
- **D.** On the first member port

#### Single questions

**78.** A library in Puebla hears from its provider: at 14:05, mail spam came from 203.0.113.9, port 4021. Part of the router's table at that time:

```text
Pro  Inside global       Inside local       Outside local     Outside global
tcp  203.0.113.9:4022    10.6.0.52:4021     192.0.2.80:443    192.0.2.80:443
tcp  203.0.113.9:4021    10.6.0.31:4020     198.51.100.7:25   198.51.100.7:25
tcp  203.0.113.9:4023    10.6.0.44:4021     192.0.2.80:443    192.0.2.80:443
udp  203.0.113.9:4021    10.6.0.60:4021     192.0.2.53:53     192.0.2.53:53
```

Which computer should be looked at? *Choose one.*

- **A.** 10.6.0.31
- **B.** 10.6.0.44
- **C.** 10.6.0.60
- **D.** 10.6.0.52

**79.** A lighthouse service in Vik watches power units over a public radio network that loses some packets. A power fault lasts about 40 seconds. Each one must be known, and nobody on the way may read the messages. What should the units use? *Choose one.*

- **A.** SNMPv3 informs, with authPriv
- **B.** SNMPv3 polling every 5 minutes, with authPriv
- **C.** SNMPv3 traps, with authPriv
- **D.** SNMPv3 informs, with authNoPriv

**80.** A bank branch in Barishal used a spare long-range module at each end of a short fibre. The link shows many errors:

```text
Module              1000BASE-ZX, both ends
Sending             +3.0 dBm
Receiving           +0.5 dBm
Receiver's range    -23 to -3 dBm
```

What should be added or changed at each end? *Choose one.*

- **A.** An attenuator in front of the receiver
- **B.** A clean connector on the receiving strand
- **C.** A module that sends with more power
- **D.** A shorter patch cable to the module

#### Case 12: The ferry office moves

> A ferry line in Stykkisholmur runs its own mail and booking servers. The zone below is on its own name servers. The line has the address block 203.0.113.0/24. The provider has delegated the reverse zone for it to the same name servers. No PTR records are in it yet.
>
> ```text
> ferry.example.          MX   10 mail1.ferry.example.
> ferry.example.          MX   20 mail2.ferry.example.
> mail1.ferry.example.    A    203.0.113.25
> booking.ferry.example.  A    203.0.113.40
> ```
>
> **Constraints**
>
> 1. From Saturday, a software firm runs the booking system. It has its own web and name servers. It must be able to add names such as pay.booking.ferry.example by itself, at any time, with addresses of its choice.
> 2. If mail1 is down, mail must arrive at mail2, a server at the address 198.51.100.25.

**81.** What should stand in the ferry line's zone for booking from Saturday on? *Choose one.*

- **A.** A CNAME record that names the firm's web server
- **B.** NS records that name the firm's name servers
- **C.** A wildcard CNAME record that names the firm's web server
- **D.** An A record with the address of the firm's web server

**82.** Some large mail services refuse the line's mail, because they find no name for 203.0.113.25. What should the team do? *Choose one.*

- **A.** Add a second A record for this address
- **B.** Add a TXT record that names this address
- **C.** Add a PTR record on its own name servers
- **D.** Ask the provider to add the PTR record for it

**83.** In a test, mail1 is switched off. The mail server at 198.51.100.25 runs, but no mail arrives there. What should be added to the zone? *Choose one.*

- **A.** An A record for mail2
- **B.** A PTR record for mail2
- **C.** A CNAME record from mail1 to mail2
- **D.** An MX record for mail2

#### Single questions

**84.** In a school in Ziguinchor, a pupil joined two wall sockets with one cable, and the network was flooded. No port shut down. Both ports go to PCs, and are set like this:

```text
switchport mode access
switchport access vlan 15
spanning-tree portfast
spanning-tree bpdufilter enable
spanning-tree bpduguard enable
```

What should be changed on such ports? *Choose one.*

- **A.** Remove BPDU guard there
- **B.** Remove the BPDU filter
- **C.** Remove PortFast
- **D.** Add root guard

**85.** A museum in Bukhara gives a new engineer, Laylo, a local account on a switch. The TACACS+ server is up. Laylo can't log in:

```text
aaa new-model
aaa authentication login default group tacacs+ local
username laylo privilege 15 secret 9 <hidden>

TACACS+ server log:  user laylo: unknown user, FAIL
```

What should be done? *Choose one.*

- **A.** Raise the timeout for the TACACS+ server
- **B.** Create Laylo's local account on the switch again
- **C.** Remove the word local from the login line
- **D.** Add Laylo's account on the TACACS+ server

**86.** An airport in Akureyri has two equal OSPF paths, A and B, to its data centre. A firewall stands on each. The two firewalls don't share their session tables, and many sessions hang. All links cost the same. Which change helps? *Choose one.*

- **A.** A higher cost for path B, set at the airport
- **B.** A higher cost for path B, set at both ends
- **C.** A static route by path A, set at the airport
- **D.** A lower dead timer on path B, set at both ends

#### Case 13: The new children's ward

> A children's hospital in Zagreb opens a ward. One switch powers everything there, and its power budget is 370 W. The switch sets aside the full power of a device's class: 7 W for a phone, 15.4 W for a camera, and 30 W for an access point (AP).
>
> Connected so far are 20 phones, 8 cameras and 3 APs. The phones come from a maker whose devices don't know CDP, but they understand LLDP. CDP is on in the switch, and LLDP is off.
>
> **Constraints**
>
> 1. Phones belong in VLAN 110, and the PCs behind them in VLAN 10.
> 2. The ward's Wi-Fi must work even when the wireless controller can't be reached. So the APs put its traffic straight into VLAN 30.
> 3. The APs' own addresses are in VLAN 50. A port carries only the VLANs that it needs.

**87.** A fourth AP must get its power from this switch. Some device can move to a power injector. What is the least that has to move? *Choose one.*

- **A.** No device at all
- **B.** One phone
- **C.** One camera
- **D.** One of the APs

**88.** The phones get their addresses from VLAN 10. Each port is an access port in VLAN 10, with voice VLAN 110. What is missing? *Choose one.*

- **A.** LLDP, turned on for the whole switch
- **B.** Trunk mode on all of these ports
- **C.** Access VLAN 110 on all of these ports
- **D.** CDP, turned on again on these ports

**89.** How should the switch port for each AP be set? *Choose one.*

- **A.** Trunk, native VLAN 50, VLANs 30 and 50 allowed
- **B.** Access port in VLAN 30, with PortFast turned on
- **C.** Trunk, native VLAN 30, VLANs 30 and 50 allowed
- **D.** Access port in VLAN 50, with PortFast turned on

#### Single questions

**90.** A cold store in Pula has a door recorder that always negotiates speed and duplex, and has no menu for it. Its transfers crawl. The two ends show:

```text
Switch port  100 Mb/s, full (set by hand)
  4821 CRC, 3990 runts, 0 late collisions
Recorder     100 Mb/s, half (auto)
  0 CRC, 2214 late collisions
```

What should be changed? *Choose one.*

- **A.** The switch port, to 1000 Mb/s
- **B.** The cable, for a new one
- **C.** The switch port, to auto
- **D.** The recorder, to a fixed speed

**91.** A fish exporter in Mbour must cut off the device with address 10.2.2.40, and nothing else. The core switch has its MAC address on the port to SW-B. On SW-B:

```text
show mac address-table address 0050.5611.2a3b
  VLAN 22   0050.5611.2a3b   DYNAMIC   Gi1/0/7
show cdp neighbors
  SW-C      Gig 1/0/7        C9200     Gig 1/0/24
```

What should the team do next? *Choose one.*

- **A.** Look up the MAC address on SW-C
- **B.** Look up the IP address again on SW-B
- **C.** Shut down port Gi1/0/24 on SW-C
- **D.** Shut down port Gi1/0/7 on SW-B

**92.** A tea estate near Sylhet has a camera at its gate. The copper cable to the switch is new, tested, and 140 m long. The link drops several times a day. There is no power along the way, but there is power at the gate. What should replace the cable? *Choose one.*

- **A.** The same copper, with the speed set to 100 Mb/s
- **B.** Fibre, with a converter at the gate
- **C.** Two copper cables, with a switch halfway
- **D.** Copper of a higher category on the same path

**93.** At a brewery in Vukovar, a switch routes between its VLANs 98 and 99. Admins in 10.6.50.0/24, behind the router 10.6.99.1, can't open SSH to it. Admins in VLAN 99 can. The switch shows:

```text
ip routing
interface Vlan98
 ip address 10.6.98.1 255.255.255.0
interface Vlan99
 ip address 10.6.99.12 255.255.255.0
!
ip default-gateway 10.6.99.1
```

What should the team do? *Choose one.*

- **A.** Add a route to 10.6.99.0/24 on the router
- **B.** Remove ip routing from the switch
- **C.** Add a helper address on Vlan99
- **D.** Add ip route 0.0.0.0 0.0.0.0 10.6.99.1

#### Case 14: An agent for the radio stations

> A group of radio stations in Merida has 40 switches. An AI agent reads their status and proposes changes. An engineer reads the evidence, decides, and runs the approved change as an Ansible playbook.
>
> The agent uses a model on the group's own server. Under a contract, the engineers may also ask an outside AI service.
>
> **Constraints**
>
> 1. The contract allows configurations and whole logs, with real names, to go to the outside service. Passwords and data about listeners go to no model.
> 2. The change window is 22:00 to 24:00. The last 30 minutes are kept free for going back.
> 3. One switch takes six minutes. As few switches as possible should change at the same time.
> 4. VLAN 40 belongs to the transmitters. By design, it exists only on SW-01 to SW-09.

**94.** Two computers on SW-12 are in VLAN 40 and have no network. The agent sends this:

```text
Cause:     VLAN 40 is not allowed on the trunk Gi1/0/24 of SW-12
Proposal:  allow VLAN 40 on Gi1/0/24
Evidence:  show interfaces trunk
  SW-12  Gi1/0/24   Vlans allowed on trunk   10,20
  SW-02  Gi1/0/12   Vlans allowed on trunk   10,20,40
  (Gi1/0/12 of SW-02 is the other end)
```

What should the engineer do? *Choose one.*

- **A.** Refuse it, and ask why the two computers are in VLAN 40
- **B.** Approve it, and run it on SW-12 in the next window
- **C.** Approve it, and run it at once on both ends of the trunk
- **D.** Refuse it, and check the spanning tree of VLAN 40 first

**95.** One evening, links on three switches went down one after another. An engineer wants the outside service to find out where it began. What should the prompt hold? *Choose one.*

- **A.** The same logs, but without names, times and passwords
- **B.** The logs of the three switches, without passwords
- **C.** The last line of each log, with made-up names
- **D.** The question and the platform, without any log

**96.** A change must go to all 40 switches in one window. Which batch size should the playbook use? *Choose one.*

- **A.** 3
- **B.** 2
- **C.** 4
- **D.** 1

#### Single questions

**97.** Travelling vets of a farm union near Hella use an IKEv2 IPsec VPN from hotels, behind NAT routers. A firewall in front of the union's VPN gateway denies everything by default. What should it let in for the VPN? *Choose one.*

- **A.** UDP 500 and TCP 4500
- **B.** UDP 500 and IP protocol 50
- **C.** UDP 4500 and TCP 443
- **D.** UDP 500 and UDP 4500

**98.** A shipping agent in Khulna needs a private range for a new office. A VPN links it to a partner that uses all of 10.0.0.0/8 and all of 192.168.0.0/16. Addresses must not be translated in the VPN. Which range should the office take? *Choose one.*

- **A.** 192.169.0.0/16
- **B.** 172.24.0.0/16
- **C.** 10.200.0.0/16
- **D.** 172.32.0.0/16

**99.** In a warehouse in Navoi, two routers on one Ethernet don't become OSPF neighbours:

```text
                 R1               R2
Address          10.7.0.1/30      10.7.0.2/29
Process ID       1                20
Area             0                0
Hello / dead     10 / 40          10 / 40
Network type     BROADCAST        BROADCAST
Priority         1                0
Cost             1                10
```

What should be made the same on both? *Choose one.*

- **A.** The cost
- **B.** The mask
- **C.** The priority
- **D.** The process ID

**100.** A hosting firm in Varazdin connects a virtualization host with two cables to one switch. The host bundles its two cards with LACP, but it only answers and never starts. Its virtual machines are in VLANs 10 and 20. How should the two switch ports be set? *Choose one.*

- **A.** One channel in mode on, as a trunk
- **B.** One channel in mode active, as a trunk
- **C.** One channel in mode passive, as a trunk
- **D.** Two separate trunks, with no channel
