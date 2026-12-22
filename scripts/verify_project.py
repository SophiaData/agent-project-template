# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
"""Verify the reusable engineering standards template contract."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

try:
    from scripts.instruction_chain import audit_sources
except ModuleNotFoundError:  # direct execution: python scripts/verify_project.py
    from instruction_chain import audit_sources

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = '.agents/skills'
SKILL_REGISTRY = '.agents/skills/README.md'
SKILL_NAME_RE = re.compile(r'[a-z][a-z0-9-]*')
NOTE_LIFECYCLES = frozenset(('proposed', 'implemented', 'rejected', 'archived'))
NOTE_CLASSES = frozenset(('feature', 'bug-fix', 'simplification', 'architecture', 'process', 'testing'))
NOTE_FILE_RE = re.compile(r'\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md\Z')
ROLE_ASSIGNMENT_RE = re.compile(
    r'(?i)\b(?:gpt|claude|codex|deepseek|dsh)\b\s*(?:is|as|acts as|serves as|负责|担任|=|:)\s*'
    r'(?:planner|implementer|reviewer|规划|开发|审核|审查)\b'
)
ROOT_AGENT_SECTIONS = (
    'Before changing code', 'Engineering rules', 'Delivery boundaries',
    'Quality commands', 'Reusable workflows',
)
DEFENSIVE_PATTERN_FILES = (
    'docs/defensive-patterns/general.md',
    'docs/defensive-patterns/data-engineering.md',
)
PATTERN_SUBSECTIONS = (
    'Applies when',
    'Required invariant',
    'Failure prevented',
    'Evidence',
    'Boundary and exception',
    'Incorrect example',
    'Correct example',
    'Enforcement',
)
DOCUMENTATION_SECTIONS = ('Document ownership', 'Writing rules', 'Maintenance', 'Records and evidence')
REQUIRED = [
    'AGENTS.md', 'CLAUDE.md', 'CONTRIBUTING.md', 'README.md', 'TEMPLATE_VERSION',
    'docs/AGENTS.md', 'docs/architecture.md', 'docs/development.md',
    'docs/coding-standards.md', 'docs/testing.md', 'docs/error-handling.md',
    'docs/documentation.md', 'docs/compatibility.md', 'docs/git-workflow.md',
    'docs/template-upgrades.md', 'docs/decisions/README.md',
    'docs/decisions/template.md', 'docs/standards/README.md',
    '.agents/notes/README.md', '.agents/notes/AGENTS.md',
    '.agents/notes/implemented/AGENTS.md', '.agents/notes/archived/AGENTS.md',
    'docs/standards/python.md', 'docs/standards/typescript.md',
    'docs/standards/java.md', 'docs/standards/data-engineering.md',
    'docs/defensive-patterns/README.md',
    *DEFENSIVE_PATTERN_FILES,
    '.github/pull_request_template.md', '.github/workflows/quality.yml',
    'project-policy.json',
    SKILL_REGISTRY, 'docs/agent-governance.md',
]

def _parse_skill_metadata(body):
    """Return (name, description, content) from the supported SKILL.md header."""
    match = re.match(
        r'\A---\r?\nname: ([a-z][a-z0-9-]*)\r?\ndescription: ([^\r\n]+)\r?\n---\r?\n',
        body,
    )
    if not match:
        return None
    return match.group(1), match.group(2).strip(), body[match.end():]


def verify_agent_instructions(root, errors):
    """Verify the instruction hierarchy and agent-neutral compatibility entry points."""
    agent_file = root / 'AGENTS.md'
    if agent_file.is_file():
        body = agent_file.read_text(encoding='utf-8')
        for section in ROOT_AGENT_SECTIONS:
            if not re.search(rf'(?m)^## {re.escape(section)}\s*(?=\r?\n|\Z)', body):
                errors.append(f'AGENTS.md missing required section: {section}')
        if len(body.splitlines()) > 120:
            errors.append('AGENTS.md is no longer a concise standing-order entry point')
        if ROLE_ASSIGNMENT_RE.search(body):
            errors.append('AGENTS.md assigns fixed roles to a model or agent')
    claude_file = root / 'CLAUDE.md'
    if claude_file.is_file():
        body = claude_file.read_text(encoding='utf-8')
        if 'AGENTS.md' not in body:
            errors.append('CLAUDE.md must point to the shared AGENTS.md source')
        if 'shared source of repository rules' not in body:
            errors.append('CLAUDE.md must declare AGENTS.md as the shared rule source')
        if ROLE_ASSIGNMENT_RE.search(body):
            errors.append('CLAUDE.md assigns fixed roles to a model or agent')
        if len(body.splitlines()) > 40:
            errors.append('CLAUDE.md compatibility entry point is too large; keep engineering rules in AGENTS.md')
    errors.extend(audit_sources(root))
    return errors


def verify_skills(root, errors):
    """Discover every project Skill and verify metadata plus the canonical registry."""
    skills_root = root / SKILL_ROOT
    registry = root / SKILL_REGISTRY
    if not skills_root.is_dir():
        errors.append(f'Missing: {SKILL_ROOT}')
        return errors
    if not registry.is_file():
        errors.append(f'Missing: {SKILL_REGISTRY}')
        return errors

    discovered = {}
    for entry in sorted(skills_root.iterdir(), key=lambda item: item.name):
        if not entry.is_dir():
            continue
        if not SKILL_NAME_RE.fullmatch(entry.name):
            errors.append(f'Invalid Skill directory name: {entry.relative_to(root).as_posix()}')
            continue
        skill_file = entry / 'SKILL.md'
        if not skill_file.is_file():
            errors.append(f'Skill directory missing SKILL.md: {entry.relative_to(root).as_posix()}')
            continue
        body = skill_file.read_text(encoding='utf-8')
        metadata = _parse_skill_metadata(body)
        rel = skill_file.relative_to(root).as_posix()
        if metadata is None:
            errors.append(f'Bad skill metadata: {rel}')
            continue
        name, description, content = metadata
        if name != entry.name:
            errors.append(f'Skill name does not match directory: {rel}')
        if not description:
            errors.append(f'Skill description is empty: {rel}')
        if not content.strip() or not re.search(r'(?m)^# .+\S.*(?=\r?\n|\Z)', content):
            errors.append(f'Skill body must contain a non-empty level-1 heading: {rel}')
        if ROLE_ASSIGNMENT_RE.search(body):
            errors.append(f'Skill assigns fixed roles to a model or agent: {rel}')
        for href in re.findall(r'!?\[[^]]*\]\(([^)]+)\)', body):
            link = href.split('#', 1)[0].split('?', 1)[0].split(' "', 1)[0]
            if not link or link.startswith(('https:', 'http:', 'mailto:')):
                continue
            location = (skill_file.parent / unquote(link)).resolve()
            if not location.is_relative_to(root) or not location.exists():
                errors.append(f'Broken/unsafe link: {rel} => {href}')
        discovered[entry.name] = rel

    registry_body = registry.read_text(encoding='utf-8')
    registry_pattern = re.compile(
        r'(?m)^\s*-\s+\[([a-z][a-z0-9-]*)\]\(([^)]+)\)\s+—\s+(.+?)\s*(?=\r?\n|\Z)'
    )
    registered = {}
    for name, target, description in registry_pattern.findall(registry_body):
        if name in registered:
            errors.append(f'Duplicate Skill registry entry: {name}')
        registered[name] = target
        expected = f'{name}/SKILL.md'
        if target.split('#', 1)[0] != expected:
            errors.append(f'Skill registry target mismatch: {name} => {target}')
        if not description.strip():
            errors.append(f'Skill registry description is empty: {name}')

    missing = sorted(set(discovered) - set(registered))
    orphaned = sorted(set(registered) - set(discovered))
    for name in missing:
        errors.append(f'Skill missing from registry: {name}')
    for name in orphaned:
        errors.append(f'Skill registry points to missing directory: {name}')
    return errors


def verify_notes(root, errors):
    """Verify the project's minimal Agent Note format without claiming DSH seals."""
    notes_root = root / '.agents/notes'
    if not notes_root.is_dir():
        return errors
    for entry in notes_root.iterdir():
        if entry.name in {'README.md', 'AGENTS.md'}:
            continue
        if not entry.is_dir() or entry.name not in NOTE_LIFECYCLES:
            errors.append(f'Unknown Agent Note lifecycle entry: {entry.relative_to(root).as_posix()}')
            continue
        for child in entry.iterdir():
            if child.name == 'AGENTS.md' and entry.name in {'implemented', 'archived'}:
                continue
            if not child.is_dir() or child.name not in NOTE_CLASSES:
                errors.append(f'Unknown Agent Note class entry: {child.relative_to(root).as_posix()}')
                continue
            for note in child.iterdir():
                rel = note.relative_to(root).as_posix()
                if not note.is_file() or note.suffix != '.md' or not NOTE_FILE_RE.fullmatch(note.name):
                    errors.append(f'Invalid Agent Note path or file: {rel}')
                    continue
                body = note.read_text(encoding='utf-8')
                lines = body.splitlines()
                if not lines or not re.fullmatch(r'# Agent Note: .+\S.*', lines[0]):
                    errors.append(f'Agent Note title is empty or malformed: {rel}')
                if len(lines) < 3 or lines[1].strip() or not re.fullmatch(r'Status: .+', lines[2]):
                    errors.append(f'Agent Note header is malformed: {rel}')
                status_lines = [line for line in lines if re.match(r'^Status:', line)]
                if len(status_lines) != 1:
                    errors.append(f'Agent Note must contain exactly one Status line: {rel}')
                    status = ''
                else:
                    status = status_lines[0][len('Status: '):].split()[0]
                expected_status = 'implemented' if entry.name == 'archived' else entry.name
                if status != expected_status:
                    errors.append(f'Agent Note status does not match lifecycle: {rel}')
                headings = [match.group(1).strip() for match in re.finditer(r'^## (.+?)\s*$', body, re.MULTILINE)]
                if not headings or headings[0] != 'Problem':
                    errors.append(f'Agent Note must start sections with Problem: {rel}')
                for required in ('Problem', 'Alternatives considered'):
                    if headings.count(required) != 1:
                        errors.append(f'Agent Note must contain one "## {required}": {rel}')
                lifecycle_sections = {
                    'proposed': ('Proposal', 'Acceptance criteria', 'Risks'),
                    'implemented': ('Decision', 'Consequences'),
                    'rejected': ('Proposal', 'Acceptance criteria', 'Risks'),
                }
                for required in lifecycle_sections.get(entry.name, ()):
                    if headings.count(required) != 1:
                        errors.append(f'Agent Note missing one "## {required}": {rel}')
                if entry.name == 'rejected' and not any('rejected' in line.lower() for line in status_lines):
                    errors.append(f'Rejected Agent Note must include rejection reason in Status: {rel}')
                if entry.name == 'archived':
                    if len(lines) < 4 or not re.fullmatch(r'Archived: \d{4}-\d{2}-\d{2}', lines[3]):
                        errors.append(f'Archived Agent Note must place Archived date after Status: {rel}')
    return errors


def verify_defensive_patterns(root, errors):
    """Require each defensive-pattern rule to carry the reviewable contract sections."""
    for rel in DEFENSIVE_PATTERN_FILES:
        file = root / rel
        if not file.is_file():
            continue  # The required-file check reports the missing document.
        body = file.read_text(encoding='utf-8')
        headings = list(re.finditer(r'(?m)^## (.+?)\s*$', body))
        if not headings:
            errors.append(f'Defensive patterns contain no rules: {rel}')
            continue
        for index, heading in enumerate(headings):
            end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
            section = body[heading.end():end]
            for required in PATTERN_SUBSECTIONS:
                pattern = rf'(?m)^### {re.escape(required)}\s*$'
                if not re.search(pattern, section):
                    errors.append(
                        f'Defensive pattern missing subsection "{required}": {rel} / {heading.group(1)}'
                    )
    return errors


def verify_documentation(root, errors):
    """Require the documentation standard to own its writing, maintenance and record rules."""
    file = root / 'docs/documentation.md'
    if not file.is_file():
        return errors  # The required-file check reports the missing document.
    body = file.read_text(encoding='utf-8')
    for section in DOCUMENTATION_SECTIONS:
        if not re.search(rf'(?m)^## {re.escape(section)}\s*$', body):
            errors.append(f'docs/documentation.md missing required section: {section}')
    return errors


def verify(root=ROOT):
    errors = []
    root = root.resolve()
    for rel in REQUIRED:
        file = root / rel
        if not file.is_file():
            errors.append(f'Missing: {rel}')
            continue
        body = file.read_text(encoding='utf-8')
        for href in re.findall(r'!?\[[^]]*\]\(([^)]+)\)', body):
            link = href.split('#', 1)[0].split('?', 1)[0].split(' "', 1)[0]
            if not link or link.startswith(('https:', 'http:', 'mailto:')):
                continue
            location = (file.parent / unquote(link)).resolve()
            if not location.is_relative_to(root) or not location.exists():
                errors.append(f'Broken/unsafe link: {rel} => {href}')
    verify_agent_instructions(root, errors)
    verify_skills(root, errors)
    verify_notes(root, errors)
    verify_defensive_patterns(root, errors)
    verify_documentation(root, errors)
    try:
        policy = json.loads((root / 'project-policy.json').read_text(encoding='utf-8'))
        version = (root / 'TEMPLATE_VERSION').read_text(encoding='utf-8').strip()
        if policy.get('schema_version') != 2 or policy.get('template_version') != version:
            errors.append('project-policy.json schema/template version mismatch')
        if policy.get('release_mode') != 'manual' or policy.get('require_checks_when_code_exists') is not True:
            errors.append('Manual release / mandatory checks cannot be disabled')
        if not isinstance(policy.get('quality_checks'), list):
            errors.append('quality_checks must be an array')
    except (OSError, ValueError) as exc:
        errors.append(f'Invalid policy or version: {exc}')
    return errors


if __name__ == '__main__':
    failures = verify()
    for error in failures:
        print('ERROR:', error, file=sys.stderr)
    if failures:
        sys.exit(1)
    print(f'Governance verified: {len(REQUIRED)} required files')
