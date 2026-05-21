from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="qplatform",
        description="Qassem Kubernetes PlatformOps CLI",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("clusters", help="List cluster environments.")
    sub.add_parser("security", help="Show security checklist.")
    sub.add_parser("roadmap", help="Show PlatformOps roadmap.")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "clusters":
        print("dev")
        print("staging")
        print("prod")
        return 0

    if args.command == "security":
        print("- RBAC enabled")
        print("- Network policies")
        print("- Secret scanning")
        print("- Image scanning")
        return 0

    if args.command == "roadmap":
        print("1. Kubernetes foundations")
        print("2. GitOps pipelines")
        print("3. Monitoring stack")
        print("4. Platform engineering")
        print("5. Multi-cluster operations")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
