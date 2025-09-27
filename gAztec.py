#!/usr/bin/env python3
"""
gAztec: Sepolia RPC Health Checker
Designed by Haseeb
Features:
- Execution RPC health check
- Beacon RPC health check
- Colorful console output with emojis
- Latency measurement
- Block number tracking
"""

import requests, time
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

# CONFIG - Replace with your RPC endpoints
EXEC_RPC = "http://127.0.0.1:8545"
BEACON_RPC = "http://127.0.0.1:5052"
CHAIN_ID_HEX = "0xaa36a7"  # Sepolia chain ID

def check_execution():
    """Check execution RPC"""
    try:
        start = time.time()
        r = requests.post(
            EXEC_RPC,
            json={"jsonrpc":"2.0","method":"eth_chainId","params":[],"id":1},
            timeout=5
        )
        latency = round((time.time()-start)*1000,2)
        chain = r.json().get("result", "Unknown")
        r2 = requests.post(
            EXEC_RPC,
            json={"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":2},
            timeout=5
        )
        block = int(r2.json().get("result","0"),16)
        status = chain==CHAIN_ID_HEX
        return status, block, latency
    except Exception as e:
        return False, None, None

def check_beacon():
    """Check beacon RPC"""
    try:
        health = requests.get(f"{BEACON_RPC}/eth/v1/node/health", timeout=5)
        sync = requests.get(f"{BEACON_RPC}/eth/v1/node/syncing", timeout=5).json()["data"]["is_syncing"]
        status = health.status_code==200 and not sync
        return status, sync
    except:
        return False, True

def display():
    """Display status in rich table"""
    exec_status, block, latency = check_execution()
    beacon_status, syncing = check_beacon()

    table = Table(title="gAztec RPC Health Checker", box=box.DOUBLE_EDGE)
    table.add_column("Node", style="cyan", justify="center")
    table.add_column("Status", style="magenta", justify="center")
    table.add_column("Info", justify="center")
    table.add_column("Latency (ms)", justify="center")

    # Execution RPC row
    exec_icon = "✅" if exec_status else "❌"
    exec_color = "green" if exec_status else "red"
    table.add_row(
        "[bold cyan]Execution RPC[/bold cyan]",
        f"[{exec_color}]{exec_icon}[/{exec_color}]",
        f"Latest block: {block if block else 'N/A'}",
        f"{latency if latency else '-'}"
    )

    # Beacon RPC row
    beacon_icon = "✅" if beacon_status else "❌"
    beacon_color = "green" if beacon_status else "red"
    table.add_row(
        "[bold cyan]Beacon RPC[/bold cyan]",
        f"[{beacon_color}]{beacon_icon}[/{beacon_color}]",
        f"Syncing: {syncing}",
        "-"
    )

    console.clear()
    console.print(Panel.fit(table, title="[bold yellow]gAztec[/bold yellow] 🔥", border_style="bright_blue"))

if name=="main":
    while True:
        display()
        time.sleep(30)  # refresh every 30 seconds
