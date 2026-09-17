from vascutrace.config import load_config


def test_load_default_config() -> None:
    config = load_config()

    assert config.data.manifest_path == (
        "/Users/francescopisu/Workspace/data/vascutrace_ASOCA_annotations/manifest.csv"
    )
    assert config.data.ccta_root == "/Users/francescopisu/Workspace/data/ASOCA"
    assert config.data.annotation_root == (
        "/Users/francescopisu/Workspace/data/vascutrace_ASOCA_annotations"
    )
    assert config.data.output_root == (
        "/Users/francescopisu/Workspace/data/vascutrace_outputs"
    )
    assert config.misc.seed == 42
    assert config.misc.device == "gpu"


def test_load_config_applies_overrides() -> None:
    config = load_config(
        overrides=["misc.seed=7", "misc.device=cpu", "experiment.name=baseline"]
    )

    assert config.misc.seed == 7
    assert config.misc.device == "cpu"
    assert config.experiment.name == "baseline"
