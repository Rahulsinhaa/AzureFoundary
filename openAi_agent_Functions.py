def get_password_reset_type() -> str:
    return (
        "To reset your password, please follow these steps:\n"
        "1. Go to the password reset page.\n"
        "2. Enter your username or email address.\n"
        "3. Follow the instructions sent to your email to complete the reset process."
    )

def get_vpn_troubleshooting_steps() -> str:
    return (
        "If you're experiencing VPN connectivity issues, please try the following steps:\n"
        "1. Check your internet connection.\n"
        "2. Ensure that your VPN client is up to date.\n"
        "3. Restart your computer and try connecting again.\n"
        "4. If the issue persists, contact IT support for further assistance."
    )


def run_local_function(function_name: str, parameters: dict) -> str:
    if function_name == "get_password_reset_type":
        return get_password_reset_type()
    elif function_name == "get_vpn_troubleshooting_steps":
        return get_vpn_troubleshooting_steps()
    else:
        raise ValueError(f"Unknown tool name: {function_name}")
