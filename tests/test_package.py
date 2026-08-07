import local_resume_ai


def test_package_exposes_version() -> None:
    assert local_resume_ai.__version__ == "0.1.0"
