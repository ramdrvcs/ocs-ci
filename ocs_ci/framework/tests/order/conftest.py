# -*- coding: utf8 -*-
"""Keep upgrade-order unit tests on one xdist worker.

These tests share process state (os.environ['RH']) across modules under
order/{z,e,a}/ and rely on pytest-order. With pytest-xdist they must share
an xdist_group so --dist loadgroup schedules them together.

tryfirst=True so the marker exists before xdist's collection hook suffixes
nodeids with @group (see xdist/remote.py).
"""

import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items):
    marker = pytest.mark.xdist_group("upgrade_order")
    for item in items:
        # Only tests under this directory tree (hook is session-wide once loaded).
        fspath = getattr(item, "fspath", None) or getattr(item, "path", None)
        if fspath is not None and "framework/tests/order" in str(fspath):
            item.add_marker(marker)
