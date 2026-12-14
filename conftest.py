"""Log provenance without changing mxdev tests or their results."""
from hashlib import sha256
from importlib.metadata import distribution, distributions
from pathlib import Path
import platform
import sys
from zipfile import ZipFile


def pytest_sessionstart(session):
    from mxdev import processing
    import packaging
    from packaging import _tokenizer, requirements

    print(sys.version, platform.system(), platform.machine())
    print(sorted((d.name, d.version) for d in distributions()))
    archive = Path("/inputs/change.whl")
    print("wheel", sha256(archive.read_bytes()).hexdigest())
    dist = distribution("packaging")
    print(dist.name, dist.version, packaging.__file__)
    assert dist.version == packaging.__version__
    assert processing.Requirement is requirements.Requirement
    with ZipFile(archive) as wheel:
        for module in (packaging, requirements, _tokenizer):
            path = Path(module.__file__)
            key = "packaging/" + path.name
            assert path.samefile(dist.locate_file(key))
            assert path.read_bytes() == wheel.read(key)
            print(key, sha256(path.read_bytes()).hexdigest())
    assert Path(processing.__file__).samefile("src/mxdev/processing.py")
    for name in ("src/mxdev/processing.py", "tests/test_processing.py", "requirements.txt"):
        print(name, sha256(Path(name).read_bytes()).hexdigest())
