import ipaddress

def analyse_ip():
    print("\n--- IP ADDRESS ANALYSER ---")
    raw = input("Enter an IPv4 or IPv6 address: ").strip()
    try:
        address = ipaddress.ip_address(raw)
    except ValueError:
        print("That is not a valid IPv4 or IPv6 address.")
        return
    print("\n--- RESULTS ---")
    print(f"Address   : {address}")
    print(f"Version   : IPv{address.version}")
    print(f"Private   : {address.is_private}")
    print(f"Global    : {address.is_global}")
    print(f"Loopback  : {address.is_loopback}")
    print(f"Multicast : {address.is_multicast}")
    print(f"Reserved  : {address.is_reserved}")
