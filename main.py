import argparse
import os
from datetime import datetime, timezone

from cassandra.cluster import Cluster
from dotenv import load_dotenv

load_dotenv()


def get_cluster():
    contact_points_raw = os.getenv("SCYLLA_CONTACT_POINTS", "127.0.0.1")
    contact_points = [cp.strip() for cp in contact_points_raw.split(",")]
    return Cluster(contact_points)


def cmd_init(args):
    cluster = get_cluster()
    session = cluster.connect()
    with open("schema.cql") as f:
        statements = [s.strip() for s in f.read().split(";") if s.strip()]
    for stmt in statements:
        session.execute(stmt)
    cluster.shutdown()
    print("Keyspace and table initialized successfully!")


def cmd_record(args):
    cluster = get_cluster()
    session = cluster.connect()
    ts = datetime.now(timezone.utc)
    session.execute(
        "INSERT INTO iot_keyspace.temperatures (device_id, ts, temp) VALUES (%s, %s, %s)",
        (args.device_id, ts, float(args.temperature)),
    )
    cluster.shutdown()
    print(f"[OK] Recorded: {args.device_id} -> {args.temperature}°C")


def cmd_read(args):
    cluster = get_cluster()
    session = cluster.connect()
    rows = session.execute(
        "SELECT ts, temp FROM iot_keyspace.temperatures WHERE device_id = %s LIMIT %s",
        (args.device_id, args.limit),
    )
    rows = list(rows)
    cluster.shutdown()
    if not rows:
        print(f"No readings found for {args.device_id}")
        return
    print(f"Showing last {len(rows)} readings for {args.device_id}:")
    for row in rows:
        ts_str = row.ts.strftime("%Y-%m-%d %H:%M:%S")
        print(f"- {ts_str}: {row.temp}°C")


def main():
    parser = argparse.ArgumentParser(description="ScyllaDB IoT Temperature CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("init", help="Initialize keyspace and table")

    record_parser = subparsers.add_parser("record", help="Record a temperature reading")
    record_parser.add_argument("device_id", help="Device identifier")
    record_parser.add_argument("temperature", type=float, help="Temperature value in Celsius")

    read_parser = subparsers.add_parser("read", help="Read temperature history for a device")
    read_parser.add_argument("device_id", help="Device identifier")
    read_parser.add_argument("--limit", type=int, default=10, help="Number of readings to return (default: 10)")

    args = parser.parse_args()

    if args.command == "init":
        cmd_init(args)
    elif args.command == "record":
        cmd_record(args)
    elif args.command == "read":
        cmd_read(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
