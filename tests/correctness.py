"""Run from the checkout root with python3 tests/correctness.py."""
from pathlib import Path
import json

skills = Path('skills')
for skill in ('using-superpowers brainstorming writing-plans test-driven-development '
              'systematic-debugging requesting-code-review verification-before-completion').split():
    assert 'correctness-engineering' in (skills / skill / 'SKILL.md').read_text(), skill
for template in ['requesting-code-review/code-reviewer', 'subagent-driven-development/implementer-prompt',
                 'subagent-driven-development/task-reviewer-prompt']:
    assert 'invariant' in (skills / (template + '.md')).read_text().split('prompt: |')[1].split('```')[0].lower(), template
base = skills / 'correctness-engineering'
for name in ['SKILL.md', 'audit.md', 'verification.md']:
    assert (base / name).is_file()
assert 'read-only' in (base / 'audit.md').read_text()
manifest = Path('.claude-plugin')
plugin = json.loads((manifest / 'plugin.json').read_text())
listing = json.loads((manifest / 'marketplace.json').read_text())['plugins'][0]
assert plugin['version'] == listing['version'] == json.loads(Path('.codex-plugin/plugin.json').read_text())['version']
print('Correctness wiring passed')
