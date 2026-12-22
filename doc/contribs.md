# 🤝 Contributions

The **`nmk-vscode`** plugin contributes to **`nmk`** features as described below.

## Plugin information

As other plugins, **`nmk-vscode`** registers its version and documentation link in [plugin information config items](https://nmk-base.readthedocs.io/en/stable/extend.html#plugin-information).

## VS Code settings

VS Code settings are contributed by this extension.

### Extensions

Contributed recommended extensions are:

- [Prettier - Code formatter](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode) -- for good-looking code formatting

### Terminals

This plugin enabled extra [terminal profiles](https://code.visualstudio.com/docs/terminal/profiles) in VS Code, all with **buildenv** [loading script](https://buildenv.readthedocs.io/en/stable/scripts.html#loading-scripts) enabled:

- **bash (buildenv)** _(default on Linux)_
- **Git Bash (buildenv)** _(default on Windows)_
- **cmd (buildenv)**
