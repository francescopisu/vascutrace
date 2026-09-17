"""Load VascuTrace configuration with OmegaConf."""

from collections.abc import Sequence
from pathlib import Path
from typing import cast

from omegaconf import DictConfig, OmegaConf

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "config" / "defaults.yaml"


def load_config(
    path: str | Path = DEFAULT_CONFIG_PATH,
    overrides: Sequence[str] = (),
) -> DictConfig:
    """Load the YAML configuration and apply optional dot-list overrides."""

    file_config = OmegaConf.load(path)
    override_config = OmegaConf.from_dotlist(list(overrides))
    config = cast(DictConfig, OmegaConf.merge(file_config, override_config))
    OmegaConf.resolve(config)
    return config
