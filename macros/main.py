"""Zensical macros entry point.

The macros plugin loads a single project-local module by path (see
``zensical.toml``, which points ``module_name`` at ``macros/main``) and
calls its :func:`define_env`. This module's only job is to load the
sibling macro modules and register each on the shared macros
environment — ``projects.py`` owns the portfolio macros and
``events.py`` owns the news macros; neither is responsible for
loading the other.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Zensical loads this file directly via spec_from_file_location rather
# than a normal package import, so this directory (macros/) isn't on
# sys.path yet — add it so `projects`, `events`, and `macro_utils` can
# be imported as plain top-level modules.
_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import events
import projects


def define_env(env) -> None:
    """Register the portfolio and news/event macros with *env*."""
    projects.define_env(env)
    events.define_env(env)
