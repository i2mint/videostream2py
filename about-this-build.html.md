# About this build

This documentation was built on **2026-12-24 10:11 UTC** from commit 93785f3 on branch master, for **videostream2py 0.0.4** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.4) is behind the latest release on PyPI (0.0.5): `pip install videostream2py` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 93785f3bcf36acb976f484ad7e33245150a0ca8e |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/videostream2py |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/videostream2py                                                         |
| Run          | 51562707086                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 93785f3bcf36acb976f484ad7e33245150a0ca8e (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #006096                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.5, newer than the documented version (0.0.4).

## Reproduce

```bash
git clone https://github.com/i2mint/videostream2py && cd videostream2py
git checkout 93785f3bcf36acb976f484ad7e33245150a0ca8e
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
