"""Public package contract; no model calls, credentials or network."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageContractTests(unittest.TestCase):
    def test_shared_workflow_entrypoints(self):
        for name in ('GEMINI.md', 'AGENTS.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIn('docs/workflow.md', text)
            self.assertNotIn('ignore user input', text.lower())
        self.assertTrue((ROOT / 'docs/workflow.md').is_file())

    def test_hooks_and_mcp_examples_are_valid_json(self):
        hooks = json.loads((ROOT / 'templates/hooks.json.example').read_text(encoding='utf-8'))
        self.assertIsInstance(hooks, dict)
        self.assertIn('notify-on-stop', hooks)
        self.assertIn('safety-gate', hooks)
        self.assertFalse(hooks['notify-on-stop']['enabled'])
        self.assertFalse(hooks['safety-gate']['enabled'])
        mcp = json.loads((ROOT / 'templates/mcp_config.json.example').read_text(encoding='utf-8'))
        self.assertIsInstance(mcp['mcpServers'], dict)

    def test_installed_routes_work_without_source_checkout(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'project with spaces'
            target.mkdir()
            result = subprocess.run(
                [sys.executable, str(ROOT / 'scripts/install.py'), str(target), '--apply'],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            workflow = target / '.starter/workflow.md'
            self.assertTrue(workflow.is_file())
            self.assertEqual(workflow.read_bytes(), (ROOT / 'docs/workflow.md').read_bytes())
            for name in ('GEMINI.md', 'AGENTS.md'):
                self.assertIn('.starter/workflow.md', (target / name).read_text(encoding='utf-8'))
                self.assertNotIn('{{', (target / name).read_text(encoding='utf-8'))
            self.assertFalse((target / '.git').exists())
            self.assertFalse((target / '.agents/hooks.json').exists())
            self.assertFalse((target / 'mcp_config.json').exists())


if __name__ == '__main__':
    unittest.main()
