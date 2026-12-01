"""Reproducible, property-based fuzzing of ten SLI-KUBE methods."""

import argparse
import logging
import random
import string
import time
from collections import defaultdict

import parser
import scanner


CERT = "-----BEGIN CERTIFICATE-----"
PRIVATE_KEY = "-----BEGIN RSA PRIVATE KEY-----"


def cases(rng):
    """Generate inputs with expected classifications and traversal depths."""
    token = "".join(rng.choices(string.digits, k=rng.randint(3, 64)))
    secret = f"fuzz-{token}"
    short = rng.choice(("", " ", "a", "ab"))
    non_text = rng.choice((None, False, 47, [], {}))
    cert = rng.choice((CERT, PRIVATE_KEY)) + "\n" + token
    user = rng.choice(("user", "USER", "service_user"))
    password = rng.choice(("password", "PWD", "admin_pass"))
    key = rng.choice(("tls.key", "TLS.CRT", "signing_key"))
    excluded_user = rng.choice(("user_domain", "user_email", "user_group"))
    excluded_pass = rng.choice(("password_hash", "pwd_path", "passwd_file"))
    values = [secret, short, " UNDEFINED ", non_text, secret]
    key_values = [short, non_text, cert, cert + "\n"]
    depth = rng.randrange(5)
    siblings = [{"b": token}, {"c": secret}]
    tree = {"a": siblings, "z": short}

    yield scanner.isValidUserName, (user,), True
    yield scanner.isValidUserName, (rng.choice((excluded_user, non_text)),), False
    yield scanner.isValidPasswordName, (password,), True
    yield scanner.isValidPasswordName, (rng.choice((excluded_pass, non_text)),), False
    yield scanner.isValidKey, (key.lower(),), True
    yield scanner.isValidKey, (rng.choice(("port", non_text)),), False
    yield scanner.checkIfValidSecret, (f"  {secret.upper()}  ",), True
    yield scanner.checkIfValidSecret, (rng.choice((short, non_text, " UNDEFINED ")),), False
    yield scanner.checkIfValidKeyValue, (cert,), True
    yield scanner.checkIfValidKeyValue, (rng.choice((short, non_text, cert.lower())),), False
    yield scanner.scanUserName, (user, values), [secret, secret]
    yield scanner.scanUserName, (excluded_user, values), []
    yield scanner.scanPasswords, (password, values), [secret, secret]
    yield scanner.scanPasswords, (excluded_pass, values), []
    yield scanner.scanKeys, (key, key_values), key_values[2:]
    yield scanner.scanKeys, ("port", key_values), []
    yield scanner.scanForSecrets, (
        {"spec": [{"user": secret, password: secret, key: cert, excluded_user: secret}]},
    ), {"user": ([secret], [], []), password: ([], [secret], []), key: ([], [], [cert])}
    yield scanner.scanForSecrets, ({"spec": [{"user": short, excluded_pass: secret}]},), {}
    yield parser.getKeyRecursively, (tree, [], depth), [
        ("a", depth), ("b", depth + 1), ("a", depth), ("c", depth + 1), ("z", depth),
    ]


def run(seed, trials):
    rng = random.Random(seed)
    counts = defaultdict(int)
    failures = defaultdict(int)
    for trial in range(trials):
        for method, args, expected in cases(rng):
            name = f"{method.__module__}.{method.__name__}"
            counts[name] += 1
            try:
                actual = method(*args)
                if method is parser.getKeyRecursively:
                    actual = args[1]
                if actual == expected and type(actual) is type(expected):
                    continue
                detail = f"expected={expected!r} actual={actual!r}"
            except Exception as error:
                detail = f"unexpected {type(error).__name__}: {error}"
            failures[name] += 1
            if failures[name] == 1:
                print(f"FAIL seed={seed} trial={trial} method={name} {detail}")

    print(f"seed={seed} trials={trials}")
    for name in sorted(counts):
        print(f"{name}: cases={counts[name]} failures={failures[name]}")
    print(f"targets={len(counts)} cases={sum(counts.values())} failures={sum(failures.values())}")
    return int(any(failures.values()))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--seed", type=int, default=6710)
    cli.add_argument("--trials", type=int, default=200)
    cli.add_argument("--forensics", metavar="LOG_FILE")
    options = cli.parse_args()
    if options.trials < 1:
        cli.error("--trials must be at least 1")
    if options.forensics:
        logging.basicConfig(
            filename=options.forensics,
            filemode="w",
            encoding="utf-8",
            level=logging.INFO,
            format="%(asctime)sZ %(name)s %(message)s",
        )
        logging.Formatter.converter = time.gmtime
    raise SystemExit(run(options.seed, options.trials))
