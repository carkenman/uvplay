# uvplay

A tiny sandbox project for learning **uv** (Python project/env management) and **direnv** (auto project environment on `cd`).

## Clone existing repo

```bash
git clone https://github.com/carkenman/uvplay.git
cd uvplay
uv sync
```

## Prereqs

### Install uv
```bash
python3 -m pip install --user uv
export PATH="$HOME/.local/bin:$PATH"
uv --version
````

(Optional) make `python` exist as `python3` on Ubuntu:

```bash
sudo apt install python-is-python3
```

### Install direnv

```bash
sudo apt update
sudo apt install direnv
```

Enable direnv in bash (`~/.bashrc`):

```bash
eval "$(direnv hook bash)"
```

Reload:

```bash
source ~/.bashrc
direnv --version
```


## Run

CLI demo:

```bash
uv run python cli.py Carl
```

HTML title fetch demo:

```bash
uv run python main.py
```

## Tests

Verbose output:

```bash
uv run pytest -v
```

## Direnv helpers

This repo includes a `.envrc` that adds a local `bin/` to your PATH.

Enable once per clone:

```bash
direnv allow
```

Available commands (when inside the repo folder):

* `uvrun`  → `uv run python main.py`
* `uvdeps` → `uv tree`
* `uvpy`   → `uv run python ...`
* `uvtest` → `uv run pytest -v`

If commands don’t appear:

```bash
direnv status
cd .. && cd -
```

## Notes

* `uv` creates an isolated, reproducible env per project.
* `direnv` just makes a few convenience commands available automatically.

