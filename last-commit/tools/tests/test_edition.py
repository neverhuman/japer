"""Validate release naming independently of the installed book edition."""
from pathlib import Path
import runpy

import pytest


def release(tmp_path, version):
    module = tmp_path / 'tools' / 'edition.py'
    module.parent.mkdir()
    module.write_bytes((Path(__file__).resolve().parents[1] / 'edition.py').read_bytes())
    (tmp_path / 'VERSION').write_text(version + '\n')
    return runpy.run_path(str(module))


@pytest.mark.parametrize('version', ['v5.0.0', '5.0', '05.0.0', '5.0.0-beta', '../v4-review'])
def test_rejects_invalid_version(tmp_path, version):
    with pytest.raises(ValueError, match='MAJOR.MINOR.PATCH'):
        release(tmp_path, version)


def test_new_major_keeps_dots_and_names_every_export(tmp_path):
    edition = release(tmp_path, '10.0.0')
    assert edition['OUT'] == tmp_path / 'v10.0.0-review'
    assert len(edition['EXPORTS']) == 8
    assert all(name.startswith('v10.0.0-') for name in edition['EXPORTS'])
    assert 'v10.0.0-The-Last-Commit.pdf' in edition['EXPORTS']
