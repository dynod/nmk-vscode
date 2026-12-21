# 📝 Changelog

Here are listed all the meaningfull changes done on **`nmk-vscode`** since version 1.0

```{note}
Only interface and important behavior changes are listed here.

The fully detailed changelog is also available on [Github](https://github.com/dynod/nmk-vscode/releases)
```

## Release 2.0

### Supported python versions

- Added support for <font color="green">Python 3.15</font>

### Breaking changes

- Removed support for <font color="red">Python 3.10</font>
- Removed [buildenv](https://buildenv.readthedocs.io/en/stable/) extension for [VSCode shell integration script](https://code.visualstudio.com/docs/terminal/shell-integration) execution in spaned shells
- Removed **vscodeSetupTaskFile** config item
- Removed **setup** VSCode task, which was automatically triggered on VSCode launch

### VS Code tasks

- Added **nmk setup** and **nmk package** manual tasks, runnable from the **Terminal > Run Task...** menu

---

## Release 1.4

- Change documentation template
- Add buildenv 2.0 install template preliminary support

---

## Release 1.2

- Update for buildenv 2 handling:
  - terminal integration in settings
  - nmk tasks for setup/build/tests

---

## Release 1.1

- Update generated settings:
  - disable environment activation in terminal (since it's already handled by buildenv integration)
  - enable yaml format on save through [Prettier extension](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode)
- Update generated tasks: identify test task as the default one
- New {ref}`${vscodeDefaultTestTask}<vscodeDefaultTestTask>` config item to identify the default test task name
- Added [Prettier extension](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode) to {ref}`${vscodeExtensionsNames}<vscodeExtensionsNames>` config item (list of extensions suggestions)
