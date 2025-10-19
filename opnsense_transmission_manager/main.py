import csv
import json
from opnsense_api_client import OPNsenseAPIClient
from transmission_rpc_client import TransmissionRPCClient
from tortuga_client import search_torrents

# --- Configuration Loading ---
def load_config(filename="config.json"):
    """Loads the configuration from a JSON file."""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Configuration file '{filename}' not found.")
        print("Please create it based on the example in the documentation.")
        exit(1)
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from '{filename}'.")
        print("Please ensure it is a valid JSON file.")
        exit(1)

CONFIG = load_config()

def export_to_csv(data, filename="export.csv"):
    """
    Exports a list of dictionaries to a CSV file.
    Assumes all dictionaries have the same keys.
    """
    if not data:
        print("No data to export.")
        return

    with open(filename, 'w', newline='') as csvfile:
        fieldnames = data[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"Data successfully exported to {filename}")

def main():
    """
    Main execution function.
    """
    # --- Initialize Clients ---
    opnsense_client = OPNsenseAPIClient(
        api_key=CONFIG["opnsense"]["api_key"],
        api_secret=CONFIG["opnsense"]["api_secret"],
        base_url=CONFIG["opnsense"]["base_url"]
    )

    transmission_client = TransmissionRPCClient(
        host=CONFIG["transmission"]["host"],
        port=CONFIG["transmission"]["port"],
        username=CONFIG["transmission"]["username"],
        password=CONFIG["transmission"]["password"]
    )

    # --- Example Workflow ---

    # 1. Search for a torrent
    print("Searching for torrents...")
    search_query = "ubuntu 24.04 desktop amd64"
    magnet_links = search_torrents(search_query)

    if not magnet_links:
        print(f"No results found for '{search_query}'")
        return

    magnet_to_add = magnet_links[0]
    print(f"Found magnet link: {magnet_to_add}")

    # 2. Add the torrent to Transmission
    print("\nAdding torrent to Transmission...")
    add_result = transmission_client.add_torrent(magnet_to_add)
    print(f"Add result: {add_result}")

    # 3. Monitor Transmission torrents
    print("\nFetching current torrents from Transmission...")
    current_torrents = transmission_client.get_torrents()
    print("Current torrents:")
    print(json.dumps(current_torrents, indent=2))

    # Export torrent list to CSV
    if current_torrents.get('arguments', {}).get('torrents'):
        export_to_csv(current_torrents['arguments']['torrents'], "transmission_status.csv")


    # 4. Get OPNsense WireGuard status
    print("\nFetching OPNsense WireGuard status...")
    try:
        wg_status = opnsense_client.get_wireguard_status()
        print("WireGuard Status:")
        print(json.dumps(wg_status, indent=2))
        # Example of exporting WG status
        # Note: The structure of wg_status needs to be known to flatten it for CSV.
        # This is a placeholder for a more robust export logic.
        if wg_status:
             export_to_csv([wg_status], "wireguard_status.csv") # Example for a simple dict
    except Exception as e:
        print(f"Could not fetch WireGuard status: {e}")
        print("Please ensure your API key, secret, and URL are correct and the user has permissions.")


if __name__ == "__main__":
    main()
