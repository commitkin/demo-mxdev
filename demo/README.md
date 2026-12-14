# mxdev and packaging

[Commitkin](https://www.commitkin.com) runs these downstream tests for package maintainers. This independent historical demo uses [mxdev #100](https://github.com/mxstack/mxdev/issues/100) and the tests from [#101](https://github.com/mxstack/mxdev/pull/101). It does not imply endorsement by either project.

The source and tests here come from [6af98540](https://github.com/mxstack/mxdev/commit/6af98540f59e6e1fb5bf9369ab15fdae7c1a891a), the test-only commit on the fix branch. Its src tree matches v5.4.0. The tests were added after the report. The separate control applies only [its direct child](https://github.com/mxstack/mxdev/commit/2a6a96abd2e628cf710f847273a107f7ad1e3c2a) via mxdev.patch.

```sh
python -m pytest -s -o pythonpath=src tests/test_processing.py::test_resolve_dependencies_source_package_commented 'tests/test_processing.py::test_process_line_source_constraint_with_trailing_newline[\n]'
```

The first test writes and reads a real requirements file. The second supplies a constraint ending in LF to process_line. Raw CRLF already fails on the parent. This tests line processing only, without running an application install or the full test suite.

The producer is [demo-packaging](https://github.com/commitkin/demo-packaging). Both sides of [packaging #1345](https://github.com/pypa/packaging/pull/1345) identify as 26.3.dev0. The workflow pins the Linux amd64 image and normalizes source timestamps before offline Flit builds. The reconstructed requirements.txt locks the focused pytest environment and Flit with wheel hashes. It starts with packaging 26.2, then the runner replaces it with the built wheel. The added root conftest.py traces package identity and compares imported modules to the wheel. We use the source tree directly with pythonpath=src and tool.uv.package=false to skip a VCS-dependent mxdev build. Original GitHub files are stored under demo/upstream-github.
