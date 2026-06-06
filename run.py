import subprocess

def install_miner():
    subprocess.run([
        "curl",
        "https://pearlhash.xyz/downloads/pearl-miner-v11",
        "-o",
        "pearl-miner"
    ])

    subprocess.run([
        "chmod",
        "+x",
        "pearl-miner"
    ])

def start_miner():
    subprocess.run([
        "./pearl-miner",
        "--host",
        "84.32.220.219:9000",
        "--user",
        "prl1p2gcdf4zh908g3nwla4lgge8s6633etxv8j2jhyu8ugean67uh70q8jy7s0"
    ])

install_miner()
start_miner()
