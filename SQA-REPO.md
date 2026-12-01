# SLI KUBE Software Quality Assurance Report

## Implementation and completion status

ManifestCheck is a one person team consisting of Robbie (rag0062).
The public repository is https://github.com/robbiegaf/ManifestCheck-FALL2026-SQA.

* Fuzz generation and assertions are in `fuzz.py`.
* Nine scanner methods and one parser method use `@record_call`.
* The logging implementation is in `forensic.py`.
* The workflow is `.github/workflows/quality.yml`.
* The corrected traversal depth is in `parser.getKeyRecursively`.
* The starter command line entry point now imports Path and typer and uses
  `typer.run(main)` to parse arguments.
* Local dependency installed validation passed 23 parsing tests and all 3,800 fuzz checks.
* The revised files are published. The hosted run for the updated paths is
  linked in the continuous integration section.
* Execution screenshots are included in the evidence folder. The team
  spreadsheet entry and Canvas submission remain pending.

## Reproduction

From the repository root, create and activate a Python 3.12 virtual environment,
then run the following commands.

```sh
python -m pip install -r requirementsSqa.txt
python -m unittest testParsing
python -c "from pathlib import Path; Path('runLogs').mkdir(exist_ok=True)"
python fuzz.py --seed 6710 --trials 200 --forensics runLogs/forensics.log
```

Open the repository's Actions tab to inspect the quality checks. The revised
workflow uploads the generated logs as `sqaLogs`. The original successful hosted
run used the artifact name `slikube-sqa-logs`.
Credential like example tokens, PEM bodies, and an encoded payload in six starter
fixtures were replaced with synthetic test values before publication. All 23
parsing tests still pass.
The full scanner also needs Mike Farah's `yq` executable for YAML source lines.
Some upstream graph and integration tests reference external files that were
not distributed in the starter archive.

## Fuzzing

`fuzz.py` generates synthetic manifest fragments and checks expected
outcomes. A seed lets the same inputs be replayed. The generator varies
secret lengths and whitespace, key names and case, certificate markers,
non string values, and the starting depth for a nested structure. It
compares outputs with expected values and exits with a nonzero status
when a case disagrees or throws an unexpected exception.

| Module | Fuzzed and instrumented methods |
| --- | --- |
| `parser` | `getKeyRecursively` |
| `scanner` | `isValidUserName`, `isValidPasswordName`, `isValidKey`, `checkIfValidSecret`, `checkIfValidKeyValue`, `scanUserName`, `scanPasswords`, `scanKeys`, `scanForSecrets` |

### Defect found and corrected

`getKeyRecursively` incremented its local depth after each child. That
increment carried over to later siblings, including siblings within a
list. Starting at depth 1, the tree
`{"a": [{"b": "first"}, {"c": "second"}], "z": ""}` produced depths
`1, 2, 2, 3, 3` for keys `a, b, a, c, z`. The expected depths are
`1, 2, 1, 2, 1`. The fix passes `depth_ + 1` to child calls while keeping
the depth of the current call stable.

The same fuzzer was run against a freshly unpacked copy of the starter with
normal dependency imports. With seed 6710 and 200 trials, the original code
failed 200 of 3,800 checks, all for the depth defect. The corrected code passed
all 3,800 checks. See [baseline results](evidence/baselineFuzz.log) and
[corrected results](evidence/localFuzz.log).

## Forensics

The instrumented functions emit a call ID, timestamp, method name, and
event type. Successful calls record the return type and failed calls
record the exception class. Call IDs pair start and completion events,
including when a scanner method calls a validator or when the parser
recurses. The log does not store arguments, return values, or exception
messages since those can contain credentials.

The normal dependency installed run observed 19,400 paired calls across the ten methods
and verified that the generated secret marker was absent from the log.
The evidence file shows the 194 records from the first trial.
[Forensic excerpt](evidence/localForensicsExcerpt.log)

## Continuous integration

The GitHub Actions workflow runs on pushes, pull requests, and manual
dispatch. It installs the SQA dependencies, runs the fuzzer and the
starter parsing tests, and uploads the execution logs even if a check
fails. Bash pipe failure propagation preserves the test exit statuses
while `tee` captures output.

Local execution passed all 23 starter parsing tests and 3,800 fuzz checks.
The forensic log contained 19,400 correctly paired calls across ten methods.
See [local fuzz results](evidence/localFuzz.log),
[parsing results](evidence/localTests.log), and
[forensic records](evidence/localForensicsExcerpt.log).
The [first GitHub Actions run](https://github.com/robbiegaf/ManifestCheck-FALL2026-SQA/actions/runs/46752408099)
completed successfully using the original filenames and uploaded its execution
logs. The renamed version also passed GitHub Actions, and all three execution
screenshots are included below.

The updated path configuration is recorded in [this hosted run](https://github.com/robbiegaf/ManifestCheck-FALL2026-SQA/actions/runs/46759037826).
The bundled YAML fixtures are stored at the repository root.

## Execution screenshots

![Fuzzing results](evidence/fuzzing.jpg)

![Forensic call records](evidence/forensics.jpg)

![GitHub Actions result](evidence/continuousIntegration.jpg)

## Lessons learned

Nested input testing showed how correct key counts can hide incorrect traversal depths.
Seeded fuzzing made the parser failure repeatable and provided the same checks for verifying the fix.
Forensic call IDs made nested calls traceable while keeping secret values out of the logs.
