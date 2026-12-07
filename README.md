# Quantum One-Liner Sprint

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/khaliefk/u-adzinsyariif-quantum-one-liner-sprint-fbe18676-r2/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/khaliefk/u-adzinsyariif-quantum-one-liner-sprint-fbe18676-r2/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

A small Python program for the make.fun bounty "Quantum One-Liner Sprint". It writes one funny line, at most 280 characters, spoken by a quantum computer.

## The line

> I need a thousand of me to vote before I can answer anything, which makes me less a supercomputer than a very cold democracy.

The joke rests on how a fault-tolerant quantum computer actually works, stated without jargon: one trustworthy answer takes many physical qubits checking each other, closer to a vote than to a lone genius at work, and the whole assembly runs near absolute zero. The machine expects to be a supercomputer and finds out it is a cold little democracy instead. That demotion carries the turn.

## How it works

`main.py` holds a pool of five original candidate lines, each built on a different corner of quantum hardware life: error correction voting, the no-cloning rule, running colder than deep space, tunnelling past the steps in between, and an entangled pair answering together. A fixed scoring rule rates each candidate:

- first-person voice, the machine speaking for itself
- a pivot in the sentence, where the setup turns
- concrete lived details, such as votes, backups, and thermostats
- a penalty for lecture voice and jargon used as a crutch
- a length sweet spot, long enough for a setup and a turn, short enough to land in one breath

The highest scoring line wins, ties broken by pool order. The program then checks the line against the gate (one line, 1 to 280 characters, valid UTF-8) and writes it to `/output/entry.txt`. When that path is unavailable, it falls back to `./entry.txt` and also tries a copy beside the script.

The program uses only the Python standard library, reads no input, and uses no randomness or network access, so every run writes the same bytes.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` where that directory is writable, and to `./entry.txt` otherwise.

## License

MIT. See [LICENSE](LICENSE).
