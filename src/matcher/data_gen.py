import csv
import random
from pathlib import Path
from datetime import datetime, timedelta


SKILLS = [
    "Python", "python ", "Java", "JavaScript",
    "Node.js", "NodeJS", "SQL", "Excel", "React"
]

CITIES = ["Lahore", "Islamabad", "Karachi", "Rawalpindi"]

TITLES = [
    "Python Developer",
    "Data Analyst",
    "Web Developer",
    "Machine Learning Engineer",
    "Software Engineer"
]

START_DATE = datetime(2026, 1, 1)


def generate_dataset(seed=42, output_dir="data/synthetic"):
    rng = random.Random(seed)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    # Generate 300 synthetic candidates
    candidates = []

    for i in range(300):
        years_exp = rng.randint(0, 10)

        # Fresh graduates have fewer skills
        if years_exp == 0:
            skill_count = rng.randint(0, 2)
        else:
            skill_count = rng.randint(1, 5)

        selected_skills = rng.sample(SKILLS, skill_count)

        candidates.append({
            "candidate_id": f"C{i + 1:03}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": "|".join(selected_skills),
            "resume_text": "Skills: " + ", ".join(selected_skills)
        })

    # Generate 60 job postings
    jobs = []

    for i in range(60):
        required = rng.sample(SKILLS, rng.randint(1, 3))
        preferred = rng.sample(SKILLS, rng.randint(1, 2))

        created_at = START_DATE + timedelta(days=i * 3)

        jobs.append({
            "job_id": f"J{i + 1:03}",
            "title": rng.choice(TITLES),
            "required_skills": "|".join(required),
            "preferred_skills": "|".join(preferred),
            "created_at": created_at.isoformat()
        })

    # Generate 1,200 application outcomes
    applications = []

    for i in range(1200):
        if i == 0:
            applied_at = START_DATE
        elif i == 1199:
            applied_at = START_DATE + timedelta(days=180, hours=23, minutes=59)
        else:
            days = rng.randint(1, 179)
            hours = rng.randint(8, 20)
            minutes = rng.randint(0, 59)

            applied_at = START_DATE + timedelta(
                days=days,
                hours=hours,
                minutes=minutes
            )

        applications.append({
            "candidate_id": rng.choice(candidates)["candidate_id"],
            "job_id": rng.choice(jobs)["job_id"],
            "applied_at": applied_at.isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    # Write CSV files with consistent formatting
    datasets = [
        (
            "candidates.csv",
            candidates,
            ["candidate_id", "city", "years_exp", "raw_skills", "resume_text"]
        ),
        (
            "jobs.csv",
            jobs,
            ["job_id", "title", "required_skills",
             "preferred_skills", "created_at"]
        ),
        (
            "applications.csv",
            applications,
            ["candidate_id", "job_id", "applied_at", "shortlisted"]
        )
    ]

    for filename, data, fields in datasets:
        file_path = output / filename

        with file_path.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=fields,
                lineterminator="\n"
            )
            writer.writeheader()
            writer.writerows(data)

    return candidates, jobs, applications


if __name__ == "__main__":
    candidates, jobs, applications = generate_dataset()

    print("Dataset generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")
