# -*- coding: utf-8 -*-
"""IDM Internet Download Manager Session Manager (v2.3.8) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "IDM Internet Download Manager Session Manager"
    version: str = "v2.3.8"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
