
ports = {
    20: 'FTP Data (Unencrypted File Transfer)',
    21: 'FTP Control (Unencrypted File Transfer)',
    22: 'SSH (Encrypted Remote Login)',
    23: 'Telnet (Unencrypted Remote Login - Avoid)',
    25: 'SMTP (Outgoing Email)',
    53: 'DNS (Domain Lookup)',
    80: 'HTTP (Unencrypted Web)',
    110: 'POP3 (Incoming Email)',
    143: 'IMAP (Incoming Email)',
    443: 'HTTPS (Encrypted Web)',
    445: 'SMB (Windows File Sharing)',
    3389: 'RDP (Windows Remote Desktop)',
}
while True:
    try:
        port = int(input('Enter a port Number (0 to quit):'))
    except ValueError:
        print('Please enter a single whole number')
        continue

    if port == 0:
        break
    print(ports.get(port, 'Unknown port'))

