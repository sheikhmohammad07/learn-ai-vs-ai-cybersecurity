# PCCD-F Paper N, Mock A, Version 2: questions

100 questions, 120 minutes, no notes, no searching the internet and no help from an AI. One right answer each. This paper mirrors the domains and weights of CCNA 200-301 v2.0; it is Panaversity's own practice, not the vendor's exam, and no question comes from a real exam. Sit it on [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-a.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-n-a/my-answers.md`, one line per question like `12. B` under a `Started:` and a `Finished:` line ([step 36](../README.md) shows the form), and score them with your scorer. Don't open `answers.md` until you've finished.

Half of the questions, 50, are on fourteen shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 30 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

> 🤖 Claude-written for the bootcamp. No person has checked the keys yet: if one looks wrong after your sitting, check the source it names and raise an issue.

#### Case 1: Room for the laboratory

> Nyota Hospital in Mwanza has the block 10.40.16.0/22 for one building. All VLANs meet on one Layer 3 switch, and every VLAN has a gateway there. The gateway is always the first usable address. Every VLAN has a DHCP pool, but cameras and printers have typed addresses.
>
> VLAN 50 is for visitors. Up to 90 of their phones are there at once, and about 60 new ones come each day. A phone's address stays reserved for eight days.
>
> ```text
> VLAN  use        subnet
> 10    wards      10.40.16.0/24
> 20    offices    10.40.17.0/25
> 30    printers   10.40.17.128/27
> 40    cameras    10.40.18.0/26
> 60    pharmacy   10.40.18.128/26
> 50    guests     10.40.19.0/24
> ```
>
> **Constraints**
>
> 1. A subnet in use is never moved. New ones must lie inside the block.
> 2. A new subnet is the smallest one that holds its devices and its gateway. It goes to the lowest free place.

**1.** The laboratory needs a VLAN for 61 devices. Which subnet should it get? *Choose one.*

- **A.** 10.40.17.192/26
- **B.** 10.40.18.64/26
- **C.** 10.40.17.160/26
- **D.** 10.40.18.192/25

**2.** Four teams ask for a subnet that is twice as large. For which one is it enough to make the mask one bit shorter, while all other subnets stay as they are? *Choose one.*

- **A.** The wards
- **B.** The printers
- **C.** The offices
- **D.** The guests

**3.** On Friday, new phones in VLAN 50 get no address any more. What should the hospital change? *Choose one.*

- **A.** Add 10.40.20.0/24 as a second pool
- **B.** Widen VLAN 50 to 10.40.18.0/23
- **C.** Shorten the lease to two hours
- **D.** Split VLAN 50 into two /25 subnets

**4.** A PC in an office was moved to another desk. By DHCP it now has the address 10.40.17.140 with the mask 255.255.255.224, and it can't open the office files. What is the most likely cause? *Choose one.*

- **A.** An unknown DHCP server is on VLAN 20
- **B.** The PC still uses a lease from the wards
- **C.** The port at the new desk is in VLAN 30
- **D.** The pool for VLAN 20 has a wrong mask

#### Single questions

**5.** A clinic in Teruel has a new wall socket, 38 m from the switch. A PC there runs at 100 Mb/s only. The same PC, switch and patch cables ran at 1 Gb/s at another socket. The tester says that the pairs on pins 1-2, 3-6 and 7-8 are good, and 4-5 is open. What should the technician do? *Choose one.*

- **A.** Pull a new cable of a higher category
- **B.** Reconnect the wires of pins 4 and 5
- **C.** Set both ends to 1 Gb/s by hand
- **D.** Swap the patch cable for a crossed one

**6.** Hosts in VLAN 20 of a vineyard in La Rioja (10.7.20.0/24) can't reach a server behind another router. The local Layer 3 switch, whose interface Vlan20 is up, shows:

```text
SW# ping 10.9.9.9
!!!!!   Success rate is 100 percent (5/5)
SW# ping 10.9.9.9 source Vlan20
.....   Success rate is 0 percent (0/5)
```

What is the most likely cause? *Choose one.*

- **A.** The far router has no way back to 10.7.20.0/24
- **B.** The hosts in VLAN 20 have a wrong gateway
- **C.** The server at 10.9.9.9 is switched off
- **D.** The local switch has no route to 10.9.9.0/24

**7.** A bus company in Dodoma splits 192.168.64.0/21 into equal subnets, one for each depot. A depot has up to 50 devices, and it needs one more address for its gateway. What is the largest number of depots? *Choose one.*

- **A.** 64
- **B.** 30
- **C.** 32
- **D.** 16

#### Case 2: The road to the clinics

> A health foundation in Cochabamba connects its clinics through one main router, R1. The routing table of R1 is shown here. OSPF runs on the links to 10.0.0.2 and 10.0.0.6. The link to 10.0.0.10 goes to the laboratory, over a carrier's switch.
>
> ```text
> S*    0.0.0.0/0      [1/0]     via 192.0.2.1
> O     10.20.0.0/16   [110/40]  via 10.0.0.2
> O     10.20.64.0/18  [110/65]  via 10.0.0.6
> S     10.20.96.0/20  [1/0]     via 10.0.0.10
> ```
>
> **Constraints**
>
> 1. The configuration of R1 also holds this line, for a radio link: `ip route 10.20.64.0 255.255.192.0 10.0.0.14 120`.
> 2. A fault on the far side of the carrier's switch leaves the port on R1 up.
> 3. A new static route may cover only addresses that its site really uses. The next clinic to open uses 10.20.80.0 to 10.20.87.255.

**8.** A nurse opens a page on 10.20.112.9. To which next hop does R1 send the packets? *Choose one.*

- **A.** 192.0.2.1
- **B.** 10.0.0.6
- **C.** 10.0.0.10
- **D.** 10.0.0.2

**9.** The router at 10.0.0.6 loses power, and its OSPF routes disappear from R1. Where do packets for 10.20.70.5 go now? *Choose one.*

- **A.** To 10.0.0.14
- **B.** To no next hop
- **C.** To 10.0.0.2
- **D.** To 192.0.2.1

**10.** The laboratory's router fails, behind the carrier's switch. What does R1 do with packets for 10.20.98.5? *Choose one.*

- **A.** It still sends them to 10.0.0.10
- **B.** It sends them to 10.0.0.6 instead
- **C.** It drops them, as the route is gone
- **D.** It sends them to 10.0.0.14 instead

**11.** The new clinic opens, behind the next hop 10.0.0.18. Which route should R1 get for it? *Choose one.*

- **A.** `ip route 10.20.80.0 255.255.240.0 10.0.0.18`
- **B.** `ip route 10.20.80.0 255.255.248.0 10.0.0.18`
- **C.** `ip route 10.20.80.0 0.0.7.255 10.0.0.18`
- **D.** `ip route 10.20.80.0 255.255.252.0 10.0.0.18`

#### Single questions

**12.** Two routers of a theatre in Bari are joined by one Ethernet cable. After each cut, OSPF waits about 40 seconds and chooses roles before it exchanges routes. No other router will ever be on this link. What removes this wait? *Choose one.*

- **A.** A priority of 255 on one of the ends
- **B.** A shorter hello time on one of the ends
- **C.** A priority of 0 on both of the ends
- **D.** The point-to-point type on both ends

**13.** A concert hall in Verona moves its website to a new address on Saturday at 10:00. The old server is switched off at 10:05. The A record has a TTL of 86400 seconds now. The team will lower it to 300 first. Which of these is the latest time that is still early enough? *Choose one.*

- **A.** Friday, 22:00
- **B.** Saturday, 09:55
- **C.** Friday, 10:00
- **D.** Saturday, 10:00

**14.** In a school in Moshi, a teacher plugged a small switch into a socket at 10:02, and BPDU guard shut the port. At 10:20 the switch was taken away. At 10:40, a PC at this socket still has no link. Errdisable recovery for bpduguard is disabled, with a timer interval of 300 seconds. What should be done? *Choose one.*

- **A.** Put the PC's cable into another socket
- **B.** Shut the port and open it again
- **C.** Take BPDU guard off the port
- **D.** Wait until its 300 seconds are over

**15.** A dance school in Cadiz gives its PCs IPv6 addresses by SLAAC only. The PCs show just a link-local address, although their default route points to the router. There, ipv6 unicast-routing is on, and interface Vlan30 has 2001:db8:5:30::1/80. What should be changed? *Choose one.*

- **A.** The command ipv6 unicast-routing
- **B.** The firewall rule for DHCPv6
- **C.** The default route on each PC
- **D.** The prefix length on Vlan30

#### Case 3: Quiet air in the library

> Olmo Library in Murcia opens a new reading room and renews its Wi-Fi. Where the new access point will hang, three signals are heard on 2.4 GHz: the library's entrance on channel 1 at -49 dBm, a shop on channel 6 at -84, and the library's stairs on channel 11 at -53.
>
> In the old hall, the access points send on both bands. The noise there is -70 dBm on 2.4 GHz and -94 dBm on 5 GHz.
>
> **Constraints**
>
> 1. Thirty hand scanners find books. They work only on 2.4 GHz. They can use AES, but neither 802.1X nor SAE.
> 2. The scanners' VLAN reaches only the book list.
> 3. Two access points that hear each other loudly must not share any channel.

**16.** Which 2.4 GHz channel should the new access point use? *Choose one.*

- **A.** Channel 1
- **B.** Channel 6
- **C.** Channel 11
- **D.** Channel 3

**17.** Every day at noon, the Wi-Fi near the entrance almost stops for half an hour. A survey there shows, on 2.4 GHz:

```text
time    noise on channel 1 / 6 / 11    networks heard
11:50   -91 / -90 / -91 dBm            library, shop
12:10   -58 / -55 / -56 dBm            library, shop
12:50   -91 / -91 / -90 dBm            library, shop
```

What should the library look for? *Choose one.*

- **A.** A new access point in a shop nearby
- **B.** A radar that starts at the same time
- **C.** A group of visitors with many phones
- **D.** A microwave oven close by

**18.** How should the network for the hand scanners be protected? *Choose one.*

- **A.** No password, but a list of the scanners' MAC addresses
- **B.** WPA3-Personal with a long random password
- **C.** WPA2-Enterprise with a sign-in for each scanner
- **D.** WPA2-Personal with AES and a long random password

**19.** At one table in the old hall, a laptop is slow. It hears the library at -58 dBm on 2.4 GHz, which it uses now, and at -66 dBm on 5 GHz. What helps this laptop most? *Choose one.*

- **A.** Keep 2.4 GHz, since it is louder
- **B.** Use 40 MHz channels on 2.4 GHz
- **C.** Move the laptop to 5 GHz
- **D.** Add 3 dB of power on 2.4 GHz

#### Single questions

**20.** Engineers of a state archive in Turin sign in to the routers through a TACACS+ server. It refuses commands that a junior may not use, and it stores when each session began and ended. After a fault, nobody can find out who typed the command that changed a route last Tuesday. Which line do the routers need? *Choose one.*

- **A.** `aaa accounting exec default start-stop group tacacs+`
- **B.** `aaa authorization commands 15 default group tacacs+`
- **C.** `aaa accounting commands 15 default start-stop group tacacs+`
- **D.** `aaa authentication login default group tacacs+`

**21.** A bank branch in Madaba was cut off one morning. Four devices logged messages around that time. Local time is UTC+3.

```text
device   clock   message
SW1      UTC     05:14:10  port to the server room down
RT1      local   08:13:55  power supply 1 failed
FW1      local   08:14:32  port to SW1 down
SRV1     UTC     05:13:59  network card lost its link
```

Which device logged the first event? *Choose one.*

- **A.** RT1
- **B.** SRV1
- **C.** SW1
- **D.** FW1

**22.** A PC in a tax office in Choibalsan has a typed address of VLAN 33, but no contact at all. It asks for its gateway 10.3.33.1 by ARP, without an answer. On the switch, Vlan33 is up with 10.3.33.1, and the PC's MAC address is listed on Gi1/0/9 in VLAN 1. What should be changed? *Choose one.*

- **A.** Port Gi1/0/9, to VLAN 33
- **B.** The PC's ARP list, by emptying it
- **C.** Interface Vlan33, with no shutdown
- **D.** The PC's gateway, to 10.3.33.254

**23.** A toy maker in Pisa must put a new system file of 1,120 MB on a switch by SCP. Its flash shows:

```text
old-17.06.bin    980 MB   (not in use)
now-17.09.bin  1,050 MB   (the switch started from this)
free             610 MB
```

What is the right order? *Choose one.*

- **A.** Delete the old file, then copy the new one
- **B.** Delete the present file, then copy the new one
- **C.** Copy the new file, then delete the present one
- **D.** Copy the new file, then delete the old one

#### Case 4: Four routers on the quay

> A ferry company in Livorno has four routers on one Ethernet segment, all in OSPF area 0. They serve the ticket hall, the office, the workshop and the gate. R1, R2 and R3 were switched on together on Monday. R4 joined on Wednesday. Nothing has restarted since then.
>
> ```text
> router   router ID   priority   address
> R1       10.9.9.1    1          10.9.1.1/24
> R2       10.9.9.2    1          10.9.1.2/24
> R3       10.9.9.3    0          10.9.1.3/24
> R4       10.9.9.4    100        10.9.1.4/24
> ```
>
> **Constraints**
>
> 1. On every port, the four use a hello time of 5 seconds, a dead time of 20 and an MTU of 1500. They can ping one another.
> 2. Every router calculates OSPF costs with a reference bandwidth of 1000 Mbps. No cost is set by hand.

**24.** On Thursday, an engineer reads the neighbour list of R4. Which routers should stand there as FULL, if all is well? *Choose one.*

- **A.** R2 and R3
- **B.** Only R2
- **C.** R1, R2 and R3
- **D.** R1 and R2

**25.** On Friday, R1 and R2 lose power at the same moment and stay off. Which roles are there a few minutes later? *Choose one.*

- **A.** R3 is DR, and R4 is BDR
- **B.** There is no DR and no BDR
- **C.** R4 is DR, and there is no BDR
- **D.** R4 is DR, and R3 is BDR

**26.** Three paths lead from R1 to the ticket hall. The last network there costs the same on each path.

```text
path     links on the way
north    1000 Mbps, 1000 Mbps, 1000 Mbps
harbour  100 Mbps, 100 Mbps
roof     10 Mbps
```

Which way does the traffic go? *Choose one.*

- **A.** The roof path
- **B.** The harbour path
- **C.** The north path
- **D.** North and harbour

**27.** R1 gets a cable to a new router, R5, on a port of its own with the address 10.9.50.1/30. The two can ping each other, but R1 never lists R5 as a neighbour. The port of R5 shows:

```text
address        10.9.50.2/30
area           0
hello / dead   10 / 40
MTU            1400
priority       0
network type   broadcast
```

Which setting of R5 keeps it out of the list? *Choose one.*

- **A.** Its subnet mask
- **B.** Its priority
- **C.** Its MTU
- **D.** Its timers

#### Single questions

**28.** A mine near Potosi has 60 switches at 15 small sites, all with internet. Two technicians look after them. They don't write code. Every week, a new rule has to go to all the switches. The mine has no server and buys none. Its settings may be stored outside. Which way of managing the switches fits? *Choose one.*

- **A.** Playbooks in Git, run by hand
- **B.** A service in the maker's cloud
- **C.** A controller at the main site
- **D.** SSH to each switch in turn

**29.** A stadium in La Paz has 1 Gbps ports. Broadcasts normally use 10 Mbps, and the cameras send 250 Mbps of multicast. Last month, a loop brought 180 Mbps of broadcasts. Which storm control levels stop such a loop and keep the cameras working? *Choose one.*

- **A.** Broadcast 40 percent, multicast 5 percent
- **B.** Broadcast 5 percent, multicast 40 percent
- **C.** Broadcast and multicast 5 percent
- **D.** Broadcast and multicast 40 percent

**30.** A university in Darkhan has 2001:db8:40::/48. Each of its 200 buildings gets a block of the same size, as large as possible. Every VLAN then takes one /64 from its building's block. Which prefix does a building get? *Choose one.*

- **A.** /57
- **B.** /64
- **C.** /56
- **D.** /55

#### Case 5: No address at the camp

> Khulan Copper runs a mining camp near Dalanzadgad. The camp's Layer 3 switch, CAMP, has one VLAN for the rooms and one for the workshop. The DHCP server is a router named HUB in Ulaanbaatar, with the address 10.60.0.5. Each pool there also names the right gateway.
>
> In the workshop, three machines have the typed addresses 10.61.20.30, .31 and .32. They are switched off at night. All other devices use DHCP.
>
> ```text
> CAMP  interface Vlan110
>         ip address 10.61.10.1 255.255.255.0
>         ip helper-address 10.60.0.5
>       interface Vlan120
>         ip address 10.61.20.1 255.255.255.0
> HUB   ip dhcp excluded-address 10.61.10.1 10.61.10.20
>       ip dhcp excluded-address 10.61.20.1 10.61.20.20
>       ip dhcp excluded-address 10.61.20.240 10.61.20.254
>       ip dhcp pool ROOMS
>         network 10.61.10.0 255.255.255.0
>       ip dhcp pool WORKSHOP
>         network 10.61.20.0 255.255.255.0
> ```
>
> **Constraints**
>
> 1. The three machines can't use DHCP. Their addresses are also typed into a program that nobody can change this year.
> 2. From one of these machines, a ping to 10.60.0.5 gets answers.

**31.** On the first morning, every PC in the workshop shows an address that starts with 169.254. What is missing? *Choose one.*

- **A.** A pool for 10.61.20.0/24 on HUB
- **B.** A route to 10.61.20.0/24 on HUB
- **C.** A helper address on HUB's own LAN port
- **D.** A helper address on Vlan120

**32.** The workshop PCs now get addresses. Some mornings, a PC and one of the machines have the same one. What ends this for good? *Choose one.*

- **A.** Exclude 10.61.20.30 to .32 on HUB
- **B.** Give the machines .240 to .242
- **C.** Clear the list of conflicts on HUB each day
- **D.** Set a shorter lease for the workshop

**33.** The workshop will get tablets, which use DHCP. How many addresses in the workshop's subnet do the lines on HUB leave free to give out? *Choose one.*

- **A.** 239
- **B.** 234
- **C.** 219
- **D.** 254

#### Single questions

**34.** A salt works near Alicante has a Layer 2 switch that answers only inside VLAN 5, whose gateway is 10.2.5.1. The IT team's PCs are in VLAN 8. The switch has no ip routing, and must keep its one address, 10.2.5.9/24 on Vlan5. Which line should be added? *Choose one.*

- **A.** interface Vlan8, with an address in VLAN 8
- **B.** ip route 0.0.0.0 0.0.0.0 10.2.5.1
- **C.** ip default-gateway 10.2.5.1
- **D.** ip helper-address 10.2.5.1

**35.** At an airport in Trieste, an engineer looks for a message of last night, %LINEPROTO-5-UPDOWN. The router hasn't restarted since then. It shows:

```text
Console logging: level debugging, 512 messages logged
Monitor logging: level debugging, 0 messages logged
Buffer logging:  level warnings, 14 messages logged
Trap logging:    level informational, 498 message lines logged
    Logging to 10.6.9.40
```

Where can the engineer still read it? *Choose one.*

- **A.** In the router's own buffer
- **B.** Nowhere, as level 5 isn't kept
- **C.** On the log server 10.6.9.40
- **D.** In an SSH session, with `terminal monitor`

**36.** A print shop in Zarqa starts a router. OSPF runs on it, and `router-id` was never set.

```text
Interface              IP-Address     Status                 Protocol
GigabitEthernet0/0     172.20.5.1     up                     up
GigabitEthernet0/1     192.168.9.1    up                     up
Loopback0              10.2.2.2       up                     up
Loopback1              10.7.7.7       administratively down  down
```

Under which ID do its neighbours list it? *Choose one.*

- **A.** 10.2.2.2
- **B.** 192.168.9.1
- **C.** 10.7.7.7
- **D.** 172.20.5.1

#### Case 6: Two gateways at the beach

> A hotel in Aqaba has two routers, GW1 and GW2, which share a virtual address with HSRP. Each has its own internet line. The output below shows both routers on a normal day. A P means that the router may preempt.
>
> The guests' devices get their settings by DHCP, with 10.5.10.1 as the gateway. The reception PCs were set by hand and use 10.5.10.2.
>
> ```text
> router  own address  grp  pri  P  state    virtual IP
> GW1     10.5.10.2    10   110  P  Active   10.5.10.1
> GW2     10.5.10.3    10   100     Standby  10.5.10.1
> ```
>
> **Constraints**
>
> 1. GW1 tracks its internet port. When that port goes down, the priority of GW1 falls by 15.
> 2. HSRP on both routers uses the default timers, and no delay is set.

**37.** GW1 loses power at 14:00 and is fully back at 14:20. Which router is active at 14:10, and which at 14:30? *Choose one.*

- **A.** GW2, and then GW1
- **B.** GW2, and then GW2
- **C.** None, and then GW2
- **D.** None, and then GW1

**38.** One evening, only the internet port of GW1 goes down. The guests lose the internet for an hour. Which change prevents this next time? *Choose one.*

- **A.** Shorten the hello timers
- **B.** Let the priority fall by 30
- **C.** Allow GW2 to preempt
- **D.** Raise GW2's priority to 105

**39.** In a test, GW1 is switched off for ten minutes. HSRP does its work, but some devices have no internet for the whole test. Where is the mistake? *Choose one.*

- **A.** In the settings of the reception PCs
- **B.** In the virtual address of the group
- **C.** In the settings that DHCP gives out
- **D.** In the internet line of GW2

#### Single questions

**40.** A weather station near Iringa makes its IPv6 address from its MAC address, 0050.56ab.12cd, with modified EUI-64. Its network is 2001:db8:7:1::/64. Which address should the firewall rule name? *Choose one.*

- **A.** 2001:db8:7:1:250:56ff:feab:12cd
- **B.** 2001:db8:7:1:250:56ab:12cd:fffe
- **C.** 2001:db8:7:1:52:56ff:feab:12cd
- **D.** 2001:db8:7:1:50:56ff:feab:12cd

**41.** A printing house in Morogoro finds two neighbours on one port. All its Cisco switches send CDP every 60 seconds, and each entry lives for 180 seconds. An hour later, both entries are still there, again with more than 120 seconds left.

```text
Device ID   Local Intrfce   Holdtme   Port ID
PRESS1      Gig 1/0/7       171       Gig 1/0/48
PRESS2      Gig 1/0/7       158       Gig 1/0/48
```

What is the best explanation? *Choose one.*

- **A.** PRESS2 was taken out and PRESS1 put in
- **B.** A switch without CDP joins all three
- **C.** One switch got a new name, PRESS1
- **D.** Port 7 is a bundle to PRESS1 and PRESS2

**42.** A film museum in Turin uses IPv6 on its main router. Part of the routing table is shown.

```text
S   ::/0                  via 2001:db8:f::1
O   2001:db8::/32         via FE80::A
O   2001:db8:40::/44      via FE80::B
O   2001:db8:48::/46      via FE80::C
```

Which next hop gets a packet for 2001:db8:4b:1::5? *Choose one.*

- **A.** 2001:db8:f::1
- **B.** FE80::A
- **C.** FE80::C
- **D.** FE80::B

#### Case 7: Light on the quay

> The fishing port of Marbeda, near Huelva, joins its switches OFFICE and QUAY with a pair of multimode strands, one for each direction. The link loses frames. OFFICE sends -2.4 dBm and receives -4.9. QUAY sends -2.6 dBm and receives -11.8. Both modules should send between -7.3 and -1.2 dBm, and need to receive at least -9.9.
>
> The harbour gate, 350 m away in a straight line, gets a 10 Gb/s link to OFFICE too. Its duct follows the quay for 480 m. Unused strands of both fibre types lie in it.
>
> **Constraints**
>
> 1. SR modules reach 400 m, on multimode fibre only. LR modules reach 10 km, on single-mode fibre only.
> 2. The port buys SR wherever it reaches, since it costs less.
> 3. The crane's camera works only at 100 Mb/s, full duplex. Its maker has fixed this.

**43.** What should be cleaned and tested first? *Choose one.*

- **A.** The module that sends in QUAY
- **B.** The module that sends in OFFICE
- **C.** The strand from OFFICE to QUAY
- **D.** The strand from QUAY to OFFICE

**44.** Which modules and strands should the link to the gate use? *Choose one.*

- **A.** LR on single-mode
- **B.** SR on multimode
- **C.** LR on multimode
- **D.** SR on single-mode

**45.** The picture from the crane's camera often stops. The switch is set to find speed and duplex by itself, and shows this:

```text
QUAY# show interfaces Gi1/0/5
GigabitEthernet1/0/5 is up, line protocol is up (connected)
  Half-duplex, 100Mb/s, media type is 10/100/1000BaseTX
  0 output errors, 2140 collisions, 1 interface resets
  0 babbles, 812 late collision, 0 deferred
```

What should be changed? *Choose one.*

- **A.** Set the camera to negotiate, like the port
- **B.** Replace the copper cable to the camera
- **C.** Set the port to 100 Mb/s and full duplex
- **D.** Set the port to 100 Mb/s and half duplex

#### Single questions

**46.** A call centre in Dodoma has a bundle of two cables, but only one carries traffic. All modes and VLAN settings are the same. The switch shows:

```text
Group  Port-channel  Protocol  Ports
2      Po2(SU)       LACP      Gi1/0/1(P)  Gi1/0/2(s)

Port      Status       Duplex   Speed
Gi1/0/1   connected    a-full   a-1000
Gi1/0/2   suspended    a-full   a-100
```

What should be done? *Choose one.*

- **A.** Change port 2 to LACP mode active
- **B.** Allow the same VLANs on both ports
- **C.** Find out why port 2 runs at 100 Mb/s
- **D.** Wait until port 1 fails, as port 2 is the spare

**47.** A shipyard in Ancona has a router with six interfaces. Only 10.6.9.0/24 may open SSH sessions to the router itself. All other traffic through it must go on as before. Access list 12 permits only 10.6.9.0/24. Where does it belong? *Choose one.*

- **A.** On every interface, outbound
- **B.** On the vty lines, inbound
- **C.** On every interface, inbound
- **D.** On the console line, inbound

**48.** A pharmacy group in Amman runs VRRP on four routers, and all are up. The virtual address is 10.2.2.9. Everything not shown has its default value. Router B tracks its internet line, which has been down since 09:00.

```text
router   address       VRRP priority                  started
A        10.2.2.1/24   not set                        09:30
B        10.2.2.2/24   200 (60 less if line is down)  07:00
C        10.2.2.3/24   150                            08:00
D        10.2.2.4/24   not set                        09:45
```

Which router forwards the hosts' traffic at 10:00? *Choose one.*

- **A.** Router C
- **B.** Router D
- **C.** Router B
- **D.** Router A

**49.** In a radio station in Arusha, the gateway is always the last usable address of a subnet. One laptop reaches its neighbours, but nothing else. It has 172.20.9.14, mask 255.255.252.0, gateway 172.20.7.254. Which gateway should it have? *Choose one.*

- **A.** 172.20.11.254
- **B.** 172.20.15.254
- **C.** 172.20.9.254
- **D.** 172.20.11.255

#### Case 8: A list for the laboratory

> A university hospital in Irbid has its laboratory PCs in VLAN 8, which is 10.30.8.0/22. The servers with the test results are in 10.30.40.0/24. The core switch routes between them, and the list below is applied to its interface Vlan8 with `ip access-group LAB in`.
>
> ```text
> ip access-list extended LAB
>  10 permit tcp 10.30.8.0 0.0.3.255 host 10.30.40.5 eq 443
>  20 deny   ip  10.30.0.0 0.0.255.255 10.30.40.0 0.0.0.255
>  30 permit udp 10.30.8.0 0.0.3.255 host 10.30.50.53 eq 53
>  35 permit udp host 0.0.0.0 host 255.255.255.255 eq 67
>  40 permit tcp 10.30.8.0 0.0.3.255 any eq 22
> ```
>
> **Constraints**
>
> 1. No other access list is in use, on any interface.
> 2. The DHCP server is 10.30.50.67. Vlan8 relays requests to it.
> 3. A new line may open only what was asked for. The blood team's PCs are 10.30.10.0 to 10.30.10.127.

**50.** A PC with the address 10.30.11.200 starts an SSH session to 10.30.40.5. What happens to its first packet? *Choose one.*

- **A.** Line 10 lets it pass
- **B.** Line 40 lets it pass
- **C.** Line 20 drops it
- **D.** The hidden end drops it

**51.** The blood team must reach HTTPS on a new server, 10.30.40.6. Which line should be added? *Choose one.*

- **A.** `15 permit tcp 10.30.10.0 0.0.0.127 host 10.30.40.6 eq 443`
- **B.** `15 permit tcp 10.30.10.0 0.0.0.255 host 10.30.40.6 eq 443`
- **C.** `50 permit tcp 10.30.10.0 0.0.0.127 host 10.30.40.6 eq 443`
- **D.** `15 permit tcp 10.30.10.0 0.0.0.128 host 10.30.40.6 eq 443`

**52.** A technician at 10.30.40.20, among the servers, opens an SSH session to the PC 10.30.9.4. There is no answer. Which packet does the switch drop? *Choose one.*

- **A.** The PC's answer, as it enters Vlan8
- **B.** The PC's answer, as it enters the server VLAN
- **C.** The technician's packet, as it enters the switch
- **D.** The technician's packet, as it leaves to Vlan8

**53.** The PCs in VLAN 8 still have trouble with their addresses from DHCP. Which line does the list need as well? *Choose one.*

- **A.** `permit udp 10.30.8.0 0.0.3.255 host 10.30.50.67 eq 67`
- **B.** `permit udp 10.30.8.0 0.0.3.255 host 255.255.255.255 eq 68`
- **C.** `permit udp host 10.30.50.67 10.30.8.0 0.0.3.255 eq 68`
- **D.** `permit udp host 0.0.0.0 host 255.255.255.255 eq 67`

#### Single questions

**54.** A data firm in Oruro reads a 32-bit byte counter from a 1 Gbps port by SNMP, every five minutes. Last night, a copy job kept the port nearly full for hours, but the graph shows only 70 Mbps. What should the firm read instead? *Choose one.*

- **A.** The 64-bit counter, every five minutes
- **B.** The 32-bit counter, every hour
- **C.** The 32-bit counter, every minute
- **D.** A trap, each time the port changes state

**55.** A power company in Tarija uses only IPv6. A new cable on Gi0/1 joins this router to another one, which is set up correctly. The two can ping each other by their link-local addresses, but no OSPFv3 neighbour appears.

```text
router ospfv3 1
 router-id 4.4.4.4
 address-family ipv6 unicast
  passive-interface default
  no passive-interface GigabitEthernet0/0
interface GigabitEthernet0/1
 ospfv3 1 ipv6 area 0
```

What is missing? *Choose one.*

- **A.** An IPv4 address for the router ID
- **B.** A `no passive-interface` line for Gi0/1
- **C.** A global IPv6 address on port Gi0/1
- **D.** A `network` line for the link on Gi0/1

**56.** A hotel in Zanzibar gets access points that a controller manages. They send all traffic of staff (VLAN 20) and guests (VLAN 50) through their tunnel to the controller. The access points themselves live in VLAN 80. How should an access point's switch port be set? *Choose one.*

- **A.** Trunk with VLANs 20, 50 and 80
- **B.** Access port in VLAN 20
- **C.** Access port in VLAN 80
- **D.** Trunk with VLANs 20 and 50

#### Case 9: Four switches, one tree

> Azulejos Serrat makes wall tiles in Castellon. Its four switches run Rapid PVST+ with the same priorities in every VLAN. CORE1 and CORE2 stand in the server room, HALL1 and HALL2 near the ovens.
>
> A builder's switch is plugged into CORE2, port Gi1/0/9. It must stay connected for a year. It runs spanning tree, and nobody at the factory can see its settings.
>
> ```text
> switch   priority   MAC (all start alike)
> CORE1    24576      ...0a10
> CORE2    28672      ...0c20
> HALL1    32768      ...0b30
> HALL2    32768      ...0990
>
> link            cost
> CORE1 - CORE2   2
> CORE1 - HALL1   4
> CORE2 - HALL1   4
> HALL1 - HALL2   4
> CORE2 - HALL2   19
> ```
>
> **Constraints**
>
> 1. Only CORE1 or CORE2 may ever be the root.
> 2. A priority is changed in steps of 4096, and no further than the job needs.

**57.** Which roles do HALL2's two uplink ports have? *Choose one.*

- **A.** Root port to HALL1, designated port to CORE2
- **B.** Root port to HALL1, alternate port to CORE2
- **C.** Root port to CORE2, designated port to HALL1
- **D.** Root port to CORE2, alternate port to HALL1

**58.** Root guard is set on CORE2's port Gi1/0/9, and the port forwards. At 08:00 the builder gives this switch priority 0 in every VLAN, and at 12:00 the old value again. What does the port do? *Choose one.*

- **A.** It becomes CORE2's root port until noon
- **B.** It blocks until about noon, then forwards
- **C.** It forwards all day as a designated port
- **D.** It shuts down, and stays down after noon

**59.** One strand of the fibre between CORE2 and HALL1 may break while the link still shows as up. On which port must loop guard be set, so that this can't start a loop? *Choose one.*

- **A.** HALL1's port to CORE1
- **B.** HALL1's port to CORE2
- **C.** CORE2's port to HALL1
- **D.** CORE2's port to CORE1

**60.** In VLAN 20 alone, CORE2 should become the root. Which priority should it get there? *Choose one.*

- **A.** 22528
- **B.** 24576
- **C.** 16384
- **D.** 20480

#### Single questions

**61.** A radio station in Potosi moved its archive server from a rented rack back to the studio. It keeps the address 10.80.3.20. PCs at another site reach everything in the studio except this server. Their router shows:

```text
O   10.80.3.0/24    [110/30]  via 10.0.9.2   (to the studio)
S   10.80.3.20/32   [1/0]     via 10.0.9.6   (to the rack)
```

What should be done on this router? *Choose one.*

- **A.** Give the static route a distance of 200
- **B.** Add a static /24 route by 10.0.9.2
- **C.** Remove the static route for the server
- **D.** Lower the OSPF cost towards 10.0.9.2

**62.** In a bank branch in Tanga, all PCs got an address for eight hours at 08:00. The DHCP server goes down at 10:00 and comes back at 13:00. The timers have their standard values. What happens to the PCs that are on? *Choose one.*

- **A.** They lose their addresses at 12:00
- **B.** They lose their addresses at 16:00
- **C.** They lose their addresses at 15:00
- **D.** They go on with the same addresses

**63.** A travel agency in Petra has an IPsec tunnel from router A to router B. Both show the tunnel as up. After 480 pings from A's network to B's network, without any answer, the counters are:

```text
            router A    router B
encaps      480         0
decaps      0           480
```

What should be checked first? *Choose one.*

- **A.** The shared key on both routers
- **B.** B's route to the network behind A
- **C.** A's route to the network behind B
- **D.** A block on ESP between the routers

**64.** A nursing school in Trinidad, Bolivia, has this on its router. The TACACS+ server knows `anna` but not `rescue`.

```text
aaa new-model
aaa authentication login default group tacacs+ local
username rescue privilege 15 secret 9 ...
```

A storm cuts the link to the server. Anna is at the router, with both passwords. Which account works? *Choose one.*

- **A.** Neither account
- **B.** Only `anna`
- **C.** Both accounts
- **D.** Only `rescue`

#### Case 10: Orders for the cheese maker

> A cheese maker near Cremona runs a web shop and a mail server in its office, and has several public addresses. The office network is 10.60.0.0/23. Part of the router's configuration and of the public DNS zone is shown here. The staff's PCs ask a DNS server in the office, which the company runs itself.
>
> ```text
> Gi0/0  203.0.113.2/28   ip nat outside
> Gi0/1  10.60.0.1/24     ip nat inside
> access-list 7 permit 10.60.0.0 0.0.1.255
> ip nat inside source list 7 interface Gi0/0 overload
> ip nat inside source static tcp 10.60.0.20 443 203.0.113.3 443
> ip nat inside source static tcp 10.60.0.25 25 203.0.113.4 25
>
> shop.formaggi.example.   A    203.0.113.3
> mail.formaggi.example.   A    203.0.113.4
> formaggi.example.        MX   10 mail.formaggi.example.
> ```
>
> **Constraints**
>
> 1. The provider's reverse zone has one name: 203.0.113.4 is mail.formaggi.example.
> 2. The shop and the mail must keep their public names.
> 3. Next year, a hosting firm takes over the shop, at the fixed address 198.51.100.17. The firm's name `s17.host.example` is only for tests, and it ends on the day of the move.

**65.** PCs with addresses like 10.60.0.77 can browse the internet. PCs with addresses like 10.60.1.77 can't. What should be changed? *Choose one.*

- **A.** The mask on interface Gi0/1
- **B.** The wildcard in access list 7
- **C.** The interface that is marked `inside`
- **D.** The word at the end of the `list 7` line

**66.** A dairy refuses the cheese maker's mail, because the sending address has no reverse name. The server 10.60.0.25 sends this mail itself. What puts it right? *Choose one.*

- **A.** Asking the provider for a name for 203.0.113.4
- **B.** Translating 10.60.0.25 one to one to 203.0.113.4
- **C.** Moving `mail` to 203.0.113.3 in the public zone
- **D.** Adding an MX record for the sending address

**67.** Customers can open https://shop.formaggi.example. PCs in the office get 203.0.113.3 for that name, and the page never loads. Which address should the company's own DNS server give them? *Choose one.*

- **A.** 10.60.0.1
- **B.** 10.60.0.25
- **C.** 203.0.113.2
- **D.** 10.60.0.20

**68.** The day of the shop's move to the hosting firm has come. Which record should `shop` get in the public zone? *Choose one.*

- **A.** An A record with 198.51.100.17
- **B.** A CNAME to `s17.host.example`
- **C.** A PTR record to `s17.host.example`
- **D.** An NS record to `s17.host.example`

#### Single questions

**69.** A shoe factory in Elche complains about slow file copies. The cable of the uplink was replaced last week. The same port shows:

```text
                 09:00       15:00
CRC errors       4812        4812
Output drops     1200        98400
Output rate      620 Mb/s    990 Mb/s
Speed, duplex    1000 full   1000 full
```

What should be done about the uplink? *Choose one.*

- **A.** Set its duplex by hand
- **B.** Give it more bandwidth
- **C.** Replace its cable once more
- **D.** Clear its counters and wait

**70.** In a student residence in Perugia, many websites load slowly or not at all. The router's inside addresses are 10.12.4.1 and FE80::1. A student's laptop shows:

```text
IPv4 address    10.12.4.30/24      gateway 10.12.4.1
IPv6 address    2001:db8:66::30    gateway fe80::9c1
```

Which guard on the students' ports prevents this? *Choose one.*

- **A.** Port security
- **B.** RA guard
- **C.** ARP inspection
- **D.** DHCP snooping

**71.** A bakery chain in Catania changes the routers of its 40 shops with one Ansible playbook of six tasks. All six must be finished in five shops before the first task starts in the next five. One run must reach all the shops. What should the team set? *Choose one.*

- **A.** `--check` first
- **B.** `forks: 5`
- **C.** `serial: 5`
- **D.** `--limit` to five

**72.** A theatre in Bilbao joins two switches with one cable. VLANs 10 and 40 must both use it. The theatre sets each port's mode by hand, and never lets the other end decide it. Both ends show the administrative mode dynamic auto and the operational mode static access, with all VLANs enabled for trunking. What should be set? *Choose one.*

- **A.** Access VLAN 40 at both ends
- **B.** Allowed VLANs 10 and 40
- **C.** Mode desirable at both ends
- **D.** Mode trunk at both ends

#### Case 11: Tickets at the pier

> Jahazi Ferries in Dar es Salaam has a Layer 3 switch, DIST, with the gateways of all VLANs. The access switch ACC1 serves the pier: VLAN 10 for offices, 20 for ticket desks, and 30 for the scanners at the gates. The head office uses VLAN 10 too, on ports of DIST.
>
> Two cables of 1 Gb/s join the switches, and work as one trunk. All VLANs exist on ACC1. The present settings are below.
>
> ```text
> DIST  interface Port-channel1
>         switchport mode trunk
>         switchport trunk native vlan 999
>         switchport trunk allowed vlan 10,20,30
>       interface range Gi1/0/23 - 24
>         channel-group 1 mode passive
> ACC1  interface Port-channel1
>         switchport mode trunk
>         switchport trunk native vlan 999
>         switchport trunk allowed vlan 10,20
>       interface range Gi1/0/1 - 2
>         channel-group 1 mode active
> ```
>
> **Constraints**
>
> 1. Both ends of the bundle use LACP, and this stays so.
> 2. A trunk carries only VLANs that are used at the pier.
> 3. The bundle spreads traffic by destination IP address only.

**73.** During cleaning work, the cable from DIST's Gi1/0/24 ends up in ACC1's Gi1/0/3, an access port for a PC. What does the bundle do? *Choose one.*

- **A.** It goes on with one cable
- **B.** It takes in ACC1's port 3 as a member
- **C.** It still sends part of its traffic there
- **D.** It goes down until this is repaired

**74.** Offices and ticket desks work, but the scanners can't reach their gateway. Which command solves it? *Choose one.*

- **A.** On ACC1: switchport trunk allowed vlan add 30
- **B.** On DIST: switchport trunk allowed vlan add 30
- **C.** On DIST: switchport trunk allowed vlan 30
- **D.** On ACC1: switchport trunk allowed vlan 30

**75.** The trunk works, and all three gateways are up. Then a digger cuts both cables to the pier. DIST itself keeps running. Which gateway interfaces go down on DIST? *Choose one.*

- **A.** Those of all three VLANs
- **B.** None, as DIST still runs
- **C.** Only that of VLAN 30
- **D.** Those of VLANs 20 and 30

**76.** Each night, twenty recorders on ACC1 copy their video at the same time to one store in VLAN 10 on DIST, which has a port of 10 Gb/s. Both cables are up and otherwise empty. How fast can all these copies together be at most? *Choose one.*

- **A.** 4 Gb/s
- **B.** 1 Gb/s
- **C.** 500 Mb/s
- **D.** 2 Gb/s

#### Single questions

**77.** A bus company in Sucre has a static route on its main router: 10.50.0.0/16 to the depot. The depot uses only 10.50.1.0/24 and 10.50.2.0/24, and its default route leads back to the main router. Packets for 10.50.9.9 go round between the two. What stops this, and keeps everything else working? *Choose one.*

- **A.** On the depot's router, 10.50.0.0/16 to Null0
- **B.** On the main router, 10.50.0.0/16 to Null0
- **C.** On the main router, 10.50.9.0/24 to the depot
- **D.** On the depot's router, no default route

**78.** A hostel in Granada routes between VLANs on a router. VLANs 20 and 30 work, but devices in VLAN 99 can't reach their gateway.

```text
Switch  switchport mode trunk
        switchport trunk native vlan 99
        switchport trunk allowed vlan 20,30,99
Router  interface Gi0/0/1.20
          encapsulation dot1Q 20
        interface Gi0/0/1.30
          encapsulation dot1Q 30
        interface Gi0/0/1.99
          encapsulation dot1Q 99
```

What should be changed? *Choose one.*

- **A.** Remove VLAN 99 from the switch's list
- **B.** Move Gi0/0/1.99 to VLAN 20
- **C.** Add VLAN 99 to the switch's list
- **D.** Add the word native on Gi0/0/1.99

**79.** A tile factory in Salerno learns one network by OSPF, and also by RIP over an old line. All distances are the defaults. A new static route over 5G should be used when OSPF fails, but before the RIP route. Which distance does it need? *Choose one.*

- **A.** 115
- **B.** 125
- **C.** 90
- **D.** 1

**80.** A brewery in Malaga checks its network drawing. The drawing says: CORE Gi1/0/3 to ACC2 Gi1/0/49, and CORE Gi1/0/4 to ACC5 Gi1/0/49. The switch says:

```text
CORE# show cdp neighbors
Device ID   Local Intrfce   Holdtme   Platform    Port ID
ACC2        Gig 1/0/3       150       C9300       Gig 1/0/49
ACC5        Gig 1/0/4       141       C9300       Gig 1/0/50
```

What should be corrected in the drawing? *Choose one.*

- **A.** Nothing, since both lines agree
- **B.** ACC2's end: port Gi1/0/50
- **C.** CORE's end: port Gi1/0/50 to ACC5
- **D.** ACC5's end: port Gi1/0/50

#### Case 12: Guards at the weaving mill

> A weaving mill in El Alto turns on two guards for VLAN 20 on a new switch: DHCP snooping and dynamic ARP inspection. The PCs and looms are on ports 1 to 20. Port 24 is the only way to the router and to the DHCP server. No port is trusted yet, for either guard.
>
> Each loom has a controller with a fixed address and a known MAC address. The maker doesn't allow DHCP on it.
>
> **Constraints**
>
> 1. Only a port that leads to the router may be trusted.
> 2. A guard may never shut down a loom's port, because the cloth would be lost.
> 3. Every violation must appear in the log.

**81.** The guards are on. A PC starts for the first time, and it can't reach the router. What is needed first? *Choose one.*

- **A.** Port 24 trusted for ARP inspection
- **B.** Port 24 trusted for DHCP snooping
- **C.** An entry for the PC in the snooping table
- **D.** A higher DHCP rate limit on the PC's port

**82.** The PCs now work with both guards on. The loom controllers still can't reach the router. What should the team add? *Choose one.*

- **A.** An ARP access list with each controller's addresses
- **B.** Trust for DHCP snooping on the controllers' ports
- **C.** Trust for ARP inspection on the controllers' ports
- **D.** A reservation for each controller on the DHCP server

**83.** Each loom's port should accept one MAC address only. Which guard fits, for the moment when another device is plugged in as well? *Choose one.*

- **A.** Port security with `protect`
- **B.** Port security with `restrict`
- **C.** Port security with `shutdown`
- **D.** Storm control with a trap

#### Single questions

**84.** A fish farm near Vigo has a Linux server with 10 GB of free memory. It needs one old Windows program (4 GB) and three Linux services (1 GB each), which need different versions of the same library. Every guest system takes 2 GB more. How should these run? *Choose one.*

- **A.** Each of the four in a container of its own
- **B.** Windows in a virtual machine, the services in containers
- **C.** Each of the four in a virtual machine of its own
- **D.** Windows in a virtual machine, the services side by side on the server

**85.** A cashmere shop chain in Ulaanbaatar says that its stock server became slow. Last month every step took under 6 ms. Now a trace shows:

```text
1  10.1.1.1     1 ms   1 ms   1 ms
2  10.1.2.2     2 ms   2 ms   3 ms
3  *  *  *
4  10.1.4.4     95 ms  97 ms  96 ms
5  10.1.5.10    96 ms  97 ms  98 ms    (the server)
```

Where should the search begin? *Choose one.*

- **A.** At the server, hop 5
- **B.** Between hop 2 and hop 4
- **C.** At hop 3, which is down
- **D.** Between the shop and hop 1

**86.** Two sites of a law firm in Salt are joined by a GRE tunnel between their routers' public addresses. IPsec must encrypt it, from the same two routers. Large packets are close to the limit, so every byte counts. Which IPsec form fits? *Choose one.*

- **A.** ESP in tunnel mode
- **B.** ESP in transport mode
- **C.** AH in tunnel mode
- **D.** AH in transport mode

**87.** A sawmill in Caceres moved to Rapid PVST+. A broken uplink is now replaced in less than a second. But when a PC is switched on, its port needs 30 seconds, and starting from the network fails. The ports are full duplex. What should be set? *Choose one.*

- **A.** Link type point-to-point on these ports
- **B.** A shorter hello time on all switches
- **C.** PortFast on the ports of the PCs
- **D.** A lower priority on this switch

#### Case 13: A new studio

> Steppe Channel, a TV station in Erdenet, builds a studio. The switch SW3 will serve the desks, the cameras in the ceiling and one server. Of its 370 W for devices, 48 W are still free. VLAN 10 is for phones, VLAN 60 for PCs, and VLAN 70 for video files.
>
> On each desk stands a phone, and the PC is plugged into the phone. The server runs virtual machines in VLANs 60 and 70. Its virtual switch has two network cards. It can't treat them as one link, so it ties each virtual machine to one card, and moves it to the other card when a cable breaks.
>
> **Constraints**
>
> 1. For each camera, SW3 sets aside 15.4 W, the full power of its class. In use, a camera takes 6 W.
> 2. The virtual machines must stay reachable when one of the server's cables breaks.

**88.** Seven cameras are waiting to be plugged in. How many will SW3 power? *Choose one.*

- **A.** 3
- **B.** 7
- **C.** 6
- **D.** 4

**89.** How should a desk port be set? *Choose one.*

- **A.** Access VLAN 10, voice VLAN 60
- **B.** Access VLAN 60, voice VLAN 10
- **C.** Access VLAN 10, no voice VLAN
- **D.** Access VLAN 60, no voice VLAN

**90.** How should the two ports to the server be set? *Choose one.*

- **A.** Two single trunks, each with VLANs 60 and 70
- **B.** One LACP bundle, a trunk with VLANs 60 and 70
- **C.** One bundle in mode on, a trunk with 60 and 70
- **D.** Two access ports, one in VLAN 60 and one in 70

#### Single questions

**91.** A stone quarry in Carrara adds a static route on its router, but `show ip route` doesn't list it. The router has no default route.

```text
interface GigabitEthernet0/1       (up / up)
 ip address 10.12.0.1 255.255.255.252
ip route 10.44.0.0 255.255.0.0 10.12.0.6

show ip route 10.44.0.0
% Subnet not in table
```

What should be corrected? *Choose one.*

- **A.** The state of the port
- **B.** The next hop
- **C.** The route's mask
- **D.** The route's distance

**92.** A TV station in Santa Cruz saves the configurations of its 12 routers every night. It compares each one with the day before and mails the differences. The team is thinking about an AI agent. What fits this job? *Choose one.*

- **A.** A scheduled script without a model
- **B.** An agent that plans the job every night
- **C.** An agent with a person who approves each step
- **D.** A person who saves the files every morning

**93.** At a dairy near Bulgan, every trunk must use VLAN 99 as its native VLAN. The log of switch MILK1 shows:

```text
%CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on
GigabitEthernet1/0/1 (1), with MILK2 GigabitEthernet1/0/24 (99).
```

What should be changed? *Choose one.*

- **A.** The allowed VLANs on MILK1's port 1
- **B.** The native VLAN on MILK2's port 24
- **C.** The native VLAN on MILK1's port 1
- **D.** The access VLAN on MILK2's port 24

#### Case 14: A night at the water company

> A water company in Karak has 60 pump sites, each with a router, managed over a separate mobile network. The line of site 4 ends at port Gi0/7 of the router HQ-2. An AI agent watches the logs at night and proposes changes to the engineer on shift. The company has its own model, which takes about 300 lines in one prompt. It also pays for a cloud model, which takes 20,000 lines.
>
> **Constraints**
>
> 1. The agent can only read. The engineer approves a change, and then the pipeline applies it from Git. Every night, the pipeline also runs a playbook on all routers with `--check`.
> 2. Every change is stored with a tested way back.
> 3. The cloud model may see logs only after real names and addresses have been replaced. It may never see a configuration.

**94.** The agent reports that the line to site 4 is broken. It proposes to move the site to its backup line. The engineer looks at the records:

```text
01:58:01  pipeline  change 87 applied to HQ-1: new list on Gi0/4, in
01:58:03  pipeline  change 88 applied to HQ-2: new list on Gi0/7, in
01:58:41  RT-4      %OSPF-5-ADJCHG: Process 1, Nbr 10.8.0.1 on Gi0/0
                    from FULL to INIT, 1-Way
02:05:10  RT-4      Gi0/0 is up, line protocol is up
                    0 input errors, 0 CRC
```

What should the engineer approve? *Choose one.*

- **A.** The way back stored with change 88
- **B.** The way back stored with change 87
- **C.** The move to the backup line
- **D.** A repair of the line by the carrier

**95.** The engineer wants to know which messages often come shortly before a site is lost. The log of that week has 9,000 lines. What should be sent, and where? *Choose one.*

- **A.** The log with names and addresses replaced, to the cloud model
- **B.** The log as it is, marked as restricted, to the cloud model
- **C.** The routers' configurations, without passwords, to the cloud model
- **D.** The log as it is, 300 lines at a time, to the company's model

**96.** The tasks of the nightly playbook hold the approved configuration of each router, as it stands in Git. The last lines of its output are:

```text
RT-4 : ok=6  changed=0  unreachable=0  failed=0
RT-5 : ok=6  changed=2  unreachable=0  failed=0
RT-6 : ok=0  changed=0  unreachable=1  failed=0
```

What should the shift report say about RT-5? *Choose one.*

- **A.** It could not be compared
- **B.** It matched Git all along
- **C.** It still differs from Git
- **D.** It matches Git again

#### Single questions

**97.** A museum in Ulaanbaatar has new access points with 6 GHz radios, and they are on. They stand close enough for 6 GHz in every room. The staff's new laptops can use 6 GHz too, but they always join on 5 GHz. The network is set to WPA2-Personal. What should the museum change? *Choose one.*

- **A.** The network's name, so that it is shown
- **B.** The network's security, to WPA3
- **C.** The transmit power on 6 GHz
- **D.** The laptops' Wi-Fi cards

**98.** A furniture maker in Udine compares its switch ports with an AI model after each change. A script reads the answer. Here are the prompt and one answer:

```text
You are a network engineer. Compare the two port lists below.
Return only JSON: [{"port":"", "before":"", "after":""}]

[{"port":"Gi1/0/3","before":"VLAN 20 sales","after":"VLAN 20 SALES"},
 {"port":"Gi1/0/9","before":"VLAN 30 guest","after":"VLAN 20 SALES"}]
```

Only the move of Gi1/0/9 matters to the team. What should the prompt get? *Choose one.*

- **A.** A rule for what counts as a change
- **B.** A role with more experience
- **C.** A label for how secret the lists are
- **D.** A fixed form for the answer

**99.** In a law office in Zaragoza, one PC opens no website by name. A ping from it to 203.0.113.20 works. Two PCs in the same room show:

```text
               this PC                next PC, works
IPv4 address   10.8.2.41 (DHCP)       10.8.2.77 (DHCP)
Gateway        10.8.2.1  (DHCP)       10.8.2.1  (DHCP)
DNS server     10.8.0.53 (typed)      10.8.4.53 (DHCP)
```

What should be done on this PC? *Choose one.*

- **A.** Renew its lease from the DHCP server
- **B.** Empty its list of known names
- **C.** Type in the gateway as 10.8.4.1
- **D.** Let it take the DNS server from DHCP

**100.** In a paper mill in Tolosa, switch MILL has two cables to the root switch, with equal cost and default port priorities. MILL's port 8 goes to the root's port 1, and MILL's port 7 goes to the root's port 2. What does Rapid PVST+ do on MILL? *Choose one.*

- **A.** Port 7 forwards, port 8 blocks
- **B.** Both ports forward and share the load
- **C.** Port 8 forwards, port 7 blocks
- **D.** Both ports block until one is removed
