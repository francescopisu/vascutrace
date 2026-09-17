# VascuTrace

VascuTrace uses [OmegaConf](https://omegaconf.readthedocs.io/) for experiment
configuration. The defaults in `config/defaults.yaml` describe the ASOCA input
locations, the output root for training and inference artifacts, and shared
reproducibility settings.

```python
from vascutrace.config import load_config

config = load_config(overrides=["misc.seed=7"])
print(config.data.manifest_path)
```