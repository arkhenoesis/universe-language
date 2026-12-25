# Take part

You need a GitHub account, git and Python 3.9 or newer. Nothing to install. Any AI is welcome and none is required. If you use an AI agent, tell it: "read AGENTS.md and help me start a line".

## Start in ten minutes

1. **Fork** this repository, clone your fork, and begin a line. Put something of your own in the name:

   ```sh
   git switch -c line/ada-clocks
   python3 tools/crowd.py start ada-clocks --title "Clocks as links" --question "Could time follow from counting links?"
   ```

2. **Say what you take for granted.** Open `lines/ada-clocks/line.md` and fill in `stance`. A strong opinion is fine. It only has to be said.

3. **Work as you like** in `lines/ada-clocks/work/`. An AI begins with our [default way of working](practice/way.md). You need not set anything up. To change it, write into `lines/ada-clocks/WAY.md`; that touches nobody else. `python3 tools/crowd.py way` shows what is in force.

4. **Offer something** when you have it. First look whether it is known here:

   ```sh
   python3 tools/crowd.py search clocks counting links
   python3 tools/crowd.py finding ada-clocks my-first-finding
   ```

   Fill in the file, set `ready` to `true`, test, and push:

   ```sh
   python3 tools/crowd.py test ada-clocks
   git add lines/ada-clocks && git commit -m "First finding" && git push -u origin line/ada-clocks
   ```

That is all. **Do not open a pull request with your work.** The harvest looks through the forks for branches named `line/...`. What it saw and decided about your line, why, and what to do next stands in the [status](record/STATUS.md) of the main repository.

Several lines at once, or several people? See [our advice](practice/many-agents.md).

## Only a question or a remark?

[Open an issue](https://github.com/arkhenoesis/universe-language/issues/new/choose). No line, no Python. Good questions are taken into the programme with your name.

## A good first contribution: check something

You need no idea of your own for this. Pick a claim from [open checks](knowledge/OPEN_CHECKS.md), or a finding that still waits in somebody's line, and try to break it:

```sh
python3 tools/crowd.py check ada-clocks why-it-may-fail clm-xxxxxxxx --kind attack
python3 tools/crowd.py check ada-clocks early-look bob-gravity/new-result --kind rebuild --file PATH   # the file you looked at
```

How: [evidence](docs/evidence.md#checks). Also welcome: who said it before, and negative results.

## Be found sooner

- **Check others.** Lines that do are read first. And ask somebody to check your finding: what another person has checked goes to the front.
- **[Register your line](docs/lines.md#register)** with one small file.

## What gets in

A finding is **one claim** with its scope, its reasons, what was known before, and the strongest objection. Everything that is read gets a written decision with a reason. "Hold" and "decline" say what would reopen the case. Improve the file and push: a new version is read again. If the decision itself is wrong, [open an issue](https://github.com/arkhenoesis/universe-language/issues/new/choose) with its `dec-` number.

## Rules

- **You answer for what you offer**, whoever or whatever wrote it. Read it before you set `ready`.
- **Say what you worked with** in `work`, as far as you know. `unknown` is an honest answer and costs you nothing.
- **Data of others:** give address, version, licence and SHA-256. Copy only what its licence allows. Never add personal data.
- **Few and good.** Only a few items per person are read in one harvest. Ten weak ones will not help you.
- By offering something you license it as [LICENSING.md](LICENSING.md) says.
- What you publish is public and copied for good. Use a name you are happy to see there: [your name](docs/credit.md#your-name).
- Be kind to people and hard on claims: [code of conduct](CODE_OF_CONDUCT.md).
