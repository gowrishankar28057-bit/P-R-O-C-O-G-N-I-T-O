"""Diagnostic-only settings. No source credentials or enable-enforcement toggle."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Fixed safe scaffold state; production configuration belongs to Phase 02+."""

    service_name: str = "PROCOGNITO"
    development_phase: str = "01"
