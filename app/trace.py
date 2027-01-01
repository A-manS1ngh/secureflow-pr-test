"""Intentionally insecure sample (SecureFlow test target). Do not use in production."""
import subprocess


def trace(host: str) -> int:
    return subprocess.call("traceroute " + host, shell=True)
