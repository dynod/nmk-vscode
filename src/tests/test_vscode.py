from pathlib import Path

from nmk.tests.tester import NmkBaseTester


class TestVSCodePlugin(NmkBaseTester):
    @property
    def templates_root(self) -> Path:
        return Path(__file__).parent / "templates"

    def test_version(self):
        self.nmk(self.prepare_project("ref_vscode.yml"), extra_args=["version"])

    def test_settings(self):
        self.nmk(
            self.prepare_project("ref_vscode.yml"),
            extra_args=[
                "vs.settings",
                "--config",
                '{"vscodeSettingsItems": {'
                + '"editor.formatOnSave":false,'
                + '"cSpell.words": ["foo"],'
                + '"files.watcherExclude": {"**/bar/**": true}'
                + "} }",
            ],
        )
        assert (self.test_folder / ".vscode" / "settings.json").is_file()

    def test_settings_disabled(self):
        self.nmk(
            self.prepare_project("ref_vscode.yml"),
            extra_args=[
                "vs.settings",
                "--config",
                '{"vscodeSettingsItems": {"editor.formatOnSave":false} }',
                "--config",
                "vscodeSettingsEnabled=False",
            ],
        )
        assert not (self.test_folder / ".vscode" / "settings.json").is_file()

    def test_launch(self):
        self.prepare_project("sample_launch.json")
        self.nmk(self.prepare_project("ref_vscode_launch.yml"), extra_args=["vs.launch"])
        assert (self.test_folder / ".vscode" / "launch.json").is_file()

    def test_launch_disabled(self):
        self.prepare_project("sample_launch.json")
        self.nmk(self.prepare_project("ref_vscode_launch.yml"), extra_args=["vs.launch", "--config", "vscodeLaunchEnabled=False"])
        assert not (self.test_folder / ".vscode" / "launch.json").is_file()

    def test_tasks(self):
        self.nmk(self.prepare_project("ref_vscode.yml"), extra_args=["vs.tasks"])
        assert (self.test_folder / ".vscode" / "tasks.json").is_file()

    def test_tasks_skipped(self):
        self.nmk(self.prepare_project("ref_vscode.yml"), extra_args=["vs.tasks", "--config", "vscodeTasksEnabled=False"])
        assert not (self.test_folder / ".vscode" / "tasks.json").is_file()

    def test_extensions(self):
        self.nmk(
            self.prepare_project("ref_vscode.yml"),
            extra_args=[
                "vs.extensions",
                "--config",
                '{"vscodeExtensionsNames": ["foo"] }',
            ],
        )
        assert (self.test_folder / ".vscode" / "extensions.json").is_file()

    def test_extensions_skipped(self):
        self.nmk(
            self.prepare_project("ref_vscode.yml"),
            extra_args=[
                "vs.extensions",
                "--config",
                '{"vscodeExtensionsNames": ["foo"] }',
                "--config",
                "vscodeExtensionsEnabled=False",
            ],
        )
        assert not (self.test_folder / ".vscode" / "extensions.json").is_file()
