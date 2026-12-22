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
- Drop legacy [buildenv](https://buildenv.readthedocs.io/en/stable/) shell support in terminal configurations

### Config items

- Added **{ref}`${vscodeExtensionsTemplate}<vscodeExtensionsTemplate>`** item to configure used template for **extensions.json** file generation
- Added **{ref}`${vscodeTasksEnabled}<vscodeTasksEnabled>`** item to enable/disable {ref}`vs.tasks<vs.tasks>` file generation task
- Added **{ref}`${vscodeExtensionsEnabled}<vscodeExtensionsEnabled>`** item to enable/disable {ref}`vs.extensions<vs.extensions>` file generation task
- Added **{ref}`${vscodeLaunchEnabled}<vscodeLaunchEnabled>`** item to enable/disable {ref}`vs.launch<vs.launch>` file generation task
- Added **{ref}`${vscodeSettingsEnabled}<vscodeSettingsEnabled>`** item to enable/disable {ref}`vs.settings<vs.settings>` file generation task

### VS Code tasks

- Added **nmk setup** and **nmk package** manual tasks, runnable from the **Terminal > Run Task...** menu

### VS Code terminals

- Added separated **"(buildenv)"** tagged terminals (instead of overriding default system terminals).<br>These terminals are still enabled as the default ones, but system terminals (which don't load the **buildenv** loading script) are still available for "out of venv" operations.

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
