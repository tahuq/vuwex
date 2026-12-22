# cucim

A compact TypeScript utility that scores changelogs against version numbers, producing results you can keep in Git and compare.

cucim: TypeScript scorer relating changelogs to release numbers


## Further material

- [Operating guide](./USAGE.md) - switches and status values
- [Rationale](./DESIGN.md) - coverage and report layout
- [Asked often](./FAQ.md) - on changelog scoring
- [Version notes](./CHANGELOG.md) - what differs per release
- [Worked samples](./EXAMPLES.md) - files beside their results
- [Built versions](../../releases) and the [wiki pages](../../wiki)

## Setting up

```sh
npm i github:gomyx/cucim
```

Single file, standard library only. Any Node from 20 upward is fine.

## Invocation

```sh
npx cucim sample.semver
```

From code:

```ts
import { run as score } from "./index";

process.exitCode = score(["--fail-fast", "releases.semver"]);
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Command options

| Option | Effect |
|---|---|
| `--silent` | suppress output; rely on the exit code |
| `--write` | save a repaired copy as <input>.fixed |
| `--fail-fast` | quit on the earliest issue |
| `--format ndjson` | each issue becomes its own JSON record |
| `--limit N` | examine no more than N entries |

## Motivation

Some context. Caret ranges treat 0.x versions differently from 1.x and above. Also, tags often begin with v although the formal SemVer syntax has no such letter.

## Problems it spots

- Whatever trails the plus sign never changes which release ranks higher.
- A candidate precedes the finished version that shares its three core numbers.
- After the hyphen, digit fields order by value and word fields by alphabet.
- A numeric component padded with zero makes the string invalid.

## Asked and answered

**Does it edit the file I give it?**
Never. `--write` creates a separate file and leaves the original alone.

**Is there a size ceiling?**
Entries are read singly, therefore disk capacity matters long before memory.

**What is the point of a single module?**
Copying it into your repository is easy, and reading it through takes minutes.

**Can it sit in a shell pipeline?**
Mostly that is how it gets used. Branch on the status value or read the NDJSON records.


## Helping out

Reports with a minimal version string that triggers the fault are handled first.

## Notes on version strings

Caret constraints are far narrower while the leading digit is still zero. The v seen on Git tags is a habit, not part of the specification. Build information after + plays no role when ordering releases. Candidates always rank below their own final release. Numbers after the hyphen are ordered numerically, words as text. Zeros used as padding are forbidden in numeric positions.

## Example report

```
cucim [repair] version #1: caret ranges treat 0.x versions differently from 1.x and abo
cucim [note] version #2: a leading v is common in tags but not part of the semver gra
cucim [repair] version #3: build metadata after + is ignored for precedence
cucim [repair] version #4: pre-release versions sort before the release with the same c
cucim [repair] version #5: numeric pre-release identifiers compare numerically, others 
cucim [pass] version #6: leading zeros in numeric fields are invalid
cucim [repair] version #7: caret ranges treat 0.x versions differently from 1.x and abo
cucim [repair] version #8: a leading v is common in tags but not part of the semver gra
```

## Verification

Each check owns a sample in tests/ with its expected output, matched byte for byte. One more sample is added per repaired defect.

## Choices made

Findings go to stdout, diagnostics to stderr. Results keep a fixed order, so reruns match. Everything is set on the command line.

## Releases

- v0.1.0: the first tag.
