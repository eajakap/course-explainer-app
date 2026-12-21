import unittest
from pathlib import Path


class ClaudeWorkflowTestCase(unittest.TestCase):
    def test_claude_workflows_use_same_oauth_secret(self):
        workflows = Path(__file__).resolve().parents[1] / '.github' / 'workflows'
        credential = 'claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}'
        for name in ('claude.yml', 'claude-code-review.yml'):
            with self.subTest(workflow=name):
                self.assertIn(credential, (workflows / name).read_text())


if __name__ == '__main__':
    unittest.main()
