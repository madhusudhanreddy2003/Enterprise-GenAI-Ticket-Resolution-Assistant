def classify_ticket(issue):

    issue = issue.lower()

    # Network
    if "vpn" in issue:
        return "Network", "Medium"

    elif "internet" in issue:
        return "Network", "Medium"

    elif "network" in issue:
        return "Network", "Medium"

    # Email
    elif "outlook" in issue:
        return "Email", "Medium"

    elif "mail" in issue:
        return "Email", "Medium"

    # Printer
    elif "printer" in issue:
        return "Printer", "Low"

    elif "printing" in issue:
        return "Printer", "Low"

    # Password
    elif "password" in issue:
        return "Access", "High"

    elif "login" in issue:
        return "Access", "High"

    elif "account locked" in issue:
        return "Access", "High"

    # Hardware
    elif "laptop" in issue:
        return "Hardware", "Medium"

    elif "slow" in issue:
        return "Hardware", "Medium"

    elif "blue screen" in issue:
        return "Hardware", "High"

    # Software
    elif "software" in issue:
        return "Software", "Medium"

    elif "application" in issue:
        return "Software", "Medium"

    # Default
    return "General", "Low"