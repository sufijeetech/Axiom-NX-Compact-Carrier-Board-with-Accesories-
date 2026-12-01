#!/usr/bin/env python3
"""Builds Axiom_NX_Guide.pdf. Usage:
  python3 tools/build_pdf.py --primary "#0B2545" --accent "#F36F21" [--logo assets/logo.png]
Requires: pip install reportlab"""
import argparse, os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.graphics.shapes import Drawing, Rect, String

ap = argparse.ArgumentParser()
ap.add_argument("--primary", default="#0B2545"); ap.add_argument("--accent", default="#F36F21")
ap.add_argument("--logo", default="assets/logo.png"); ap.add_argument("--out", default="Axiom_NX_Guide.pdf")
a = ap.parse_args()
P, A = colors.HexColor(a.primary), colors.HexColor(a.accent)
LIGHT = colors.HexColor("#F3F5F9"); GREY = colors.HexColor("#5A6472")
PW, PH = A4; LM = 18*mm
logo = a.logo if os.path.exists(a.logo) else None

st = lambda n, **k: ParagraphStyle(n, **k)
B  = st("b", fontName="Helvetica", fontSize=9.8, leading=14.5, textColor=colors.HexColor("#1F2933"))
H1 = st("h1", fontName="Helvetica-Bold", fontSize=17, leading=22, textColor=P, spaceBefore=12, spaceAfter=6)
H2 = st("h2", fontName="Helvetica-Bold", fontSize=11.5, textColor=P, spaceBefore=8, spaceAfter=3)
CODE = st("c", fontName="Courier", fontSize=8.4, leading=11.2, textColor=colors.HexColor("#E6EDF5"), spaceBefore=0, spaceAfter=0)
CELL = st("cell", parent=B, fontSize=8.8, leading=12)
CELLB = st("cellb", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white)

def h1(n, t): return [Paragraph(f'<font color="{a.accent}">{n:02d}</font>&nbsp;&nbsp;{t}', H1), HRFlowable(width=28*mm, thickness=2.5, color=A, hAlign="LEFT", spaceBefore=4, spaceAfter=10)]
def code(t):
    box = Table([[Preformatted(t, CODE)]], colWidths=[PW-2*LM])
    box.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#0F1B2D")),("LINEBEFORE",(0,0),(0,-1),3,A),("PADDING",(0,0),(-1,-1),7)]))
    return KeepTogether([box, Spacer(1, 8)])
def para(t): return Paragraph(t, B)
def sub(t): return Paragraph(t, H2)
def bullets(items): return ListFlowable([ListItem(Paragraph(i, B), leftIndent=12) for i in items], bulletType="bullet", bulletColor=A, leftIndent=12, bulletFontSize=7)
def callout(kind, text):
    c = {"TIP": colors.HexColor("#1B8A5A"), "NOTE": P, "WARNING": colors.HexColor("#C0392B")}[kind]
    t = Table([[Paragraph(f'<font color="{c.hexval()}"><b>{kind}</b></font><br/>{text}', CELL)]], colWidths=[PW-2*LM])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),LIGHT),("LINEBEFORE",(0,0),(0,-1),3.5,c),("PADDING",(0,0),(-1,-1),8)]))
    return [t, Spacer(1, 7)]
def table(rows, widths, head=True):
    data = [[Paragraph(str(c), CELLB if (head and i == 0) else CELL) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    s = [("VALIGN",(0,0),(-1,-1),"TOP"),("PADDING",(0,0),(-1,-1),6),("LINEBELOW",(0,0),(-1,-1),0.4,colors.HexColor("#D5DAE1"))]
    s += [("BACKGROUND",(0,0),(-1,0),P)] if head else []
    s += [("ROWBACKGROUNDS",(0,1 if head else 0),(-1,-1),[colors.white, LIGHT])]
    t.setStyle(TableStyle(s)); return [t, Spacer(1, 8)]
def flow(steps):
    n = len(steps); w = PW-2*LM; bw = w/n-6; d = Drawing(w, 46)
    for i, s in enumerate(steps):
        x = i*(bw+6)
        d.add(Rect(x, 8, bw, 30, rx=4, ry=4, fillColor=P if i % 2 == 0 else A, strokeColor=None))
        d.add(String(x+bw/2, 20, s, textAnchor="middle", fontName="Helvetica-Bold", fontSize=6.8, fillColor=colors.white))
        d.add(String(x+4, 41, str(i+1), fontName="Helvetica-Bold", fontSize=7, fillColor=GREY))
    return d

def page(c, d):
    c.saveState()
    c.setFillColor(P); c.rect(0, PH-16*mm, PW, 16*mm, fill=1, stroke=0)
    c.setFillColor(A); c.rect(0, PH-17.5*mm, PW, 1.5*mm, fill=1, stroke=0)
    if logo: c.drawImage(logo, LM, PH-14*mm, height=11*mm, width=40*mm, preserveAspectRatio=True, mask="auto")
    else:
        c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 13); c.drawString(LM, PH-10.8*mm, "SUFI JEE TECH")
    c.setFillColor(colors.white); c.setFont("Helvetica", 8); c.drawRightString(PW-LM, PH-10.5*mm, "Axiom NX Setup Guide  |  sjtech.pk")
    c.setStrokeColor(colors.HexColor("#D5DAE1")); c.line(LM, 14*mm, PW-LM, 14*mm)
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5)
    c.drawString(LM, 9.5*mm, "(c) Sufi Jee Tech. Based in part on PX4 documentation (CC BY 4.0).")
    c.drawRightString(PW-LM, 9.5*mm, f"Page {d.page}"); c.restoreState()
def cover(c, d):
    c.saveState(); c.setFillColor(P); c.rect(0, PH-135*mm, PW, 135*mm, fill=1, stroke=0)
    c.setFillColor(A); c.rect(0, PH-139*mm, PW, 4*mm, fill=1, stroke=0)
    if logo: c.drawImage(logo, LM, PH-38*mm, height=18*mm, width=60*mm, preserveAspectRatio=True, mask="auto")
    else:
        c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 20); c.drawString(LM, PH-30*mm, "SUFI JEE TECH")
        c.setFont("Helvetica", 9); c.drawString(LM, PH-36*mm, "Electronic Components & Development Boards")
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 34); c.drawString(LM, PH-82*mm, "Axiom NX")
    c.setFont("Helvetica-Bold", 22); c.drawString(LM, PH-95*mm, "Compact Carrier Board")
    c.setFillColor(A); c.setFont("Helvetica", 13); c.drawString(LM, PH-109*mm, "Installation, Setup & Troubleshooting Guide")
    c.setFillColor(colors.white); c.setFont("Helvetica", 9); c.drawString(LM, PH-122*mm, "For NVIDIA Jetson Orin NX & Orin Nano  |  JetPack 6.0  |  Ubuntu 22.04  |  ROS 2 Humble")
    c.setFillColor(GREY); c.setFont("Helvetica", 7.5); c.drawString(LM, 12*mm, "sjtech.pk  |  Revision 1.1  |  NVIDIA, Jetson and Orin are trademarks of NVIDIA Corporation.")
    c.restoreState()

s = [Spacer(1, 124*mm), sub("Welcome")]
s.append(para("Thanks for choosing the Axiom NX. This guide walks you through getting the board from the box to a working, remotely accessible Jetson: flashing the operating system, getting it on your network, and checking that everything is healthy. Most people finish in under an hour, and the part that takes longest is the download."))
s += [Spacer(1, 6), sub("What's in this guide")]
s += table([["01","Meet the board"],["02","Before you start"],["03","Flashing JetPack"],["04","First boot, WiFi and SSH"],["05","Checking that it all works"],["06","Setting up for development"],["07","When something goes wrong"],["08","Common questions"]],[14*mm, 150*mm], head=False)
s.append(PageBreak())

s += h1(1, "Meet the board")
s.append(para("The Axiom NX Compact Carrier Board holds an NVIDIA Jetson Orin NX or Orin Nano module and brings its ports out in a small footprint. It suits edge AI, robotics, drones and computer-vision work, anywhere you need real GPU power in a small, low-power package. Sufi Jee Tech supplies it as a ready-to-run kit."))
s.append(sub("What you receive"))
s += table([["Item","Details"],["Compute module","NVIDIA Jetson Orin NX 16GB"],["Storage","256GB industrial SSD (NVMe)"],["Wireless","WiFi module"],["Expansion","One M.2 Key-E 2230 slot and one M.2 Key-M 2230 slot"],["Extras","Cable set for the carrier board, plus a fan that fits Orin NX, Orin Nano and Xavier NX"],["Price","Rs 875,000 PKR, tax included"]],[40*mm,124*mm])
s.append(sub("About the Orin NX 16GB module"))
s.append(para("These figures are NVIDIA's published numbers for the module itself, so they describe the compute on the board rather than the carrier."))
s += table([["Spec","Value"],["CPU","8-core Arm Cortex-A78AE"],["GPU","1024-core Ampere with 32 Tensor Cores"],["AI performance","Up to 100 TOPS (sparse INT8)"],["Memory","16GB 128-bit LPDDR5"]],[40*mm,124*mm])
s += callout("NOTE", "For connector positions, pinouts and voltage limits, use the official datasheet supplied with the board, and check it before you wire anything.")

s += h1(2, "Before you start")
s.append(para("A little preparation saves a lot of frustration later. You will need:"))
s += table([["What","Why"],["An Ubuntu 22.04 PC","Flashing runs from here. A real install is more reliable than a virtual machine."],["NVIDIA SDK Manager","It does the flashing. You need a free NVIDIA developer account to download it."],["A USB-C data cable","Some cables only charge. If the board never shows up, try a different cable first."],["Monitor, keyboard, mouse","Only for the first boot. After that you can work over SSH."],["WiFi in range","So the Jetson can join your network. Keep your PC on the same network."],["Free disk space","JetPack downloads are large, so leave plenty of room on the PC."]],[48*mm,116*mm])
s.append(sub("A quick check before you begin"))
s.append(bullets(["Place the board on a non-conductive surface and keep the fan and heatsink clear.","Make sure your power supply is within the range given in the datasheet.","Check that the SSD and WiFi module are seated properly.","Decide on a username and password now. You will set them during flashing and need them later."]))

s.append(CondPageBreak(90*mm))
s += h1(3, "Flashing JetPack")
s.append(para("The board ships ready for you to install the operating system. We tested this process with <b>JetPack 6.0</b> (based on Ubuntu 22.04) and <b>ROS 2 Humble</b>, which are the versions the PX4-Autopilot community currently supports."))
s += [Spacer(1, 6), flow(["Recovery","USB-C","SDK Manager","Jetson Linux","Pre-config+NVMe","Flash","Switch: EMMC"]), Spacer(1, 4)]
for i, x in enumerate(["<b>Put the board in recovery mode</b> with the small sliding switch.","<b>Plug in the USB-C cable</b> between your PC and the board's flashing port. This port is only for flashing. You can't use it for debugging.","<b>Open NVIDIA SDK Manager</b> and sign in. You can use the online or offline installer.","<b>Pick the Jetson Linux components</b> and nothing else. The board disconnects once flashing finishes, so extra components would never install.","<b>Set up the OEM configuration.</b> Choose Pre-config, which skips Ubuntu's first-run screens, then pick a username and password and write them down. For storage, choose <b>NVMe</b>, since your SSD is the main drive.","<b>Click Flash</b> and wait. It takes several minutes, and the fan will spin up, so make sure nothing blocks it.","<b>Switch back to normal boot.</b> Recovery mode is skipped only on the first reboot after flashing. Unplug the power and slide the switch to <b>EMMC</b>."], 1):
    s += [para(f'<font color="{a.accent}"><b>{i}.</b></font>&nbsp; {x}'), Spacer(1, 3)]
s += callout("WARNING", "Don't skip step 7. If the switch stays in the recovery position, the board drops back into recovery every time it is powered on and never reaches Ubuntu.")
s += callout("NOTE", "The switch and USB-C port locations come from the PX4 guide for the Holybro Pixhawk Jetson baseboard. Check where they are on the Axiom NX in the datasheet.")

s += h1(4, "First boot, WiFi and SSH")
s.append(para("Connect the monitor, keyboard and mouse, then power the board. After the first boot, sign in with the username and password you chose earlier. Open a terminal and run:"))
s.append(code("ip addr show"))
s.append(para("Look for the entry named <b>wlan0</b>. In our example it shows <font name='Courier'>inet 192.168.1.190/24</font>, so the Jetson's address is 192.168.1.190. Write yours down."))
s.append(sub("No WiFi showing up?"))
s.append(para("Boards with the Intel 8265NGW card sometimes need a driver before WiFi works. Realtek RTL8822CE cards normally work straight away. If yours is the Intel card, install the driver and reboot:"))
s.append(code("sudo apt-get install -y backport-iwlwifi-dkms\nsudo reboot"))
s.append(sub("Connecting from your PC"))
s.append(para("Now you can log in remotely using your own username and the address you found:"))
s.append(code("ssh <username>@192.168.1.190"))
s += callout("TIP", "Once SSH works you can unplug the monitor and peripherals. If you'd like to skip typing the password every time, run scripts/ssh_key_setup.sh from your PC.")

s.append(CondPageBreak(90*mm))
s += h1(5, "Checking that it all works")
s.append(para("Before you build anything, take two minutes to confirm the install is healthy. You can run the commands below one by one, or just run <font name='Courier'>scripts/post_flash_verify.sh</font> to do the lot."))
s += table([["Check","Command","What you should see"],["JetPack release","cat /etc/nv_tegra_release","A line starting R36 (JetPack 6)"],["JetPack packages","dpkg -l | grep nvidia-jetpack","The package listed"],["SSD in use","lsblk","nvme0n1 mounted as /"],["Memory","free -h","Roughly 16 GB"],["Power mode","sudo nvpmodel -q","Your current mode"],["Temperatures","python3 scripts/system_check.py","Low at idle"]],[34*mm,70*mm,60*mm])
s.append(sub("Power mode and performance"))
s.append(para("The Jetson balances speed against heat and power. These commands let you check the current mode, change it and lock the clocks for consistent benchmark results."))
s.append(code("sudo nvpmodel -q          # show current mode\nsudo nvpmodel -m 0        # choose a mode (see /etc/nvpmodel.conf)\nsudo jetson_clocks        # lock clocks to maximum for benchmarking"))
s.append(sub("Adding the full JetPack stack and a monitor"))
s.append(code("sudo apt update && sudo apt install nvidia-jetpack\nsudo pip3 install -U jetson-stats   # then run: jtop"))
s += callout("TIP", "Faster modes run hotter. If the board will live in an enclosure, leave room for the fan to move air.")

s += h1(6, "Setting up for development")
s.append(para("These are the tools you will want for most projects:"))
s.append(code("sudo apt update\nsudo apt install build-essential cmake git genromfs kconfig-frontends"))
s.append(para("The repository also includes a few small scripts to save you typing:"))
s += table([["Script","What it does"],["scripts/setup_dev_env.sh","Installs the development tools above"],["scripts/network_check.sh","Shows your IP addresses and tests the internet"],["scripts/install_wifi_driver.sh","Installs the Intel WiFi driver"],["scripts/post_flash_verify.sh","Runs the checks from section 5"],["scripts/power_mode.sh","Shows or changes the power mode"],["scripts/install_jtop.sh","Installs the jtop monitor"],["scripts/ssh_key_setup.sh","Sets up passwordless SSH from your PC"],["scripts/system_check.py","Prints model, JetPack, disk and temperature"]],[62*mm,102*mm])

s.append(CondPageBreak(90*mm))
s += h1(7, "When something goes wrong")
s += table([["What you see","Usual cause","What to try"],
["SDK Manager can't find the board","The board isn't in recovery mode, the wrong USB-C port is in use, or the cable only charges","Power off, set the recovery switch, use the flashing port with a data cable, then run <font name='Courier'>lsusb | grep -i nvidia</font> on your PC"],
["Flashing stalls or fails","A flaky USB link, a virtual machine, or too little disk space","Plug straight into the PC on a native Ubuntu 22.04 install, free up space and try again"],
["Blank screen after flashing","The board is still in recovery mode, or first boot hasn't finished","Slide the switch to EMMC, power-cycle and give it a few minutes"],
["Boots into recovery every time","The switch was left in the recovery position","Move it back to EMMC"],
["No WiFi interface","The Intel card needs its driver","Install backport-iwlwifi-dkms and reboot"],
["SSH refuses or times out","Wrong IP address, or a different network","Check the address with ip addr show, make sure both machines share a network, and run <font name='Courier'>sudo systemctl status ssh</font>"],
["Loud fan or hot board","A high power mode or blocked airflow","Clear the airflow or choose a lower nvpmodel mode"],
["Ethernet switch not working (PX4 baseboards)","The flight controller isn't powered","Power the flight controller as well. The XT30 input alone doesn't power the Ethernet switch"]],[40*mm,50*mm,74*mm])

s += h1(8, "Common questions")
for q, ans in [("Which JetPack should I use?","JetPack 6.0 on Ubuntu 22.04. It's what this guide was tested with, and it works with ROS 2 Humble."),("Can I use the flashing USB-C port for debugging?","No. It only works for flashing. For day-to-day access use SSH, or the HDMI console."),("I forgot my username and password.","They're the ones you chose in SDK Manager. If they're lost, the quickest fix is to flash the board again.")]:
    s += [sub(q), para(ans)]
SimpleDocTemplate(a.out, pagesize=A4, topMargin=24*mm, bottomMargin=18*mm, leftMargin=LM, rightMargin=LM, title="Axiom NX Compact Carrier Board - Setup Guide", author="Sufi Jee Tech").build(s, onFirstPage=cover, onLaterPages=page)
print("Built", a.out)
