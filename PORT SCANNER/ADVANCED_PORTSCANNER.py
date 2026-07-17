#!/usr/bin/python3

from socket import *
from threading import Thread
import optparse


def connScan(tgtHost, tgtPort):
    try:
        sock = socket(AF_INET, SOCK_STREAM)
        sock.connect((tgtHost, tgtPort))
        print("[+] %d/tcp open" % tgtPort)
    except:
        print("[-] %d/tcp closed" % tgtPort)
    finally:
        sock.close()


def portScan(tgtHost, tgtPorts):

    try:
        tgtIP = gethostbyname(tgtHost)
    except:
        print("Unknown Host %s" % tgtHost)
        return

    try:
        tgtName = gethostbyaddr(tgtIP)
        print("[+] Scan Results for: " + tgtName[0])
    except:
        print("[+] Scan Results for: " + tgtIP)

    setdefaulttimeout(1)

    for tgtPort in tgtPorts:
        t = Thread(
            target=connScan,
            args=(tgtHost, int(tgtPort))
        )
        t.start()


def main():

    parser = optparse.OptionParser(
        "Usage: -H <target host> -P <target port>"
    )

    parser.add_option(
        "-H",
        dest="tgtHost",
        type="string",
        help="specify target host"
    )

    parser.add_option(
        "-P",
        dest="tgtPort",
        type="string",
        help="specify target ports separated by commas"
    )

    (options, args) = parser.parse_args()

    tgtHost = options.tgtHost
    tgtPorts = str(options.tgtPort).split(',')

    if tgtHost is None or tgtPorts[0] is None:
        print(parser.usage)
        return

    portScan(tgtHost, tgtPorts)


if __name__ == '__main__':
    main()
