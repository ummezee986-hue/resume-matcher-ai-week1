from src.matcher.data_gen import generate_dataset


def test_dataset_counts(tmp_path):
    output_dir = tmp_path / "dataset"

    candidates, jobs, applications = generate_dataset(
        seed=42,
        output_dir=output_dir
    )

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_same_seed_produces_identical_files(tmp_path):
    run1_dir = tmp_path / "run1"
    run2_dir = tmp_path / "run2"

    generate_dataset(seed=42, output_dir=run1_dir)
    generate_dataset(seed=42, output_dir=run2_dir)

    filenames = [
        "candidates.csv",
        "jobs.csv",
        "applications.csv"
    ]

    for filename in filenames:
        file1 = (run1_dir / filename).read_bytes()
        file2 = (run2_dir / filename).read_bytes()

        assert file1 == file2, f"{filename} is not reproducible"


def test_shortlisted_values_are_binary(tmp_path):
    _, _, applications = generate_dataset(
        seed=42,
        output_dir=tmp_path / "applications"
    )

    for application in applications:
        assert application["shortlisted"] in (0, 1)
