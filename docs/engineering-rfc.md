# Engineering RFC: Smart Resume-to-Job Matching Assistant

Project: Smart Resume-to-Job Matching Assistant
Task: Week 1 - Task 2
Document Type: Engineering RFC
Status: Proposed Design

## 1. Two-Stage Architecture Flow

The Smart Resume-to-Job Matching Assistant will use a two-stage architecture to match candidates with suitable jobs. The system is designed to handle 50,000 candidates and 5,000 active job postings.

### Stage 1: Fast Job Retrieval

The first stage will quickly find the top 100 jobs that may be suitable for a candidate.

• A skill-based inverted index will connect skills with the jobs that require them.

• Vector search will find jobs with similar meanings in their descriptions.

• Results from both methods will be combined and duplicate jobs will be removed.

• Job embeddings and skill indexes will be prepared in advance to make searching faster.

• The target retrieval time will be less than 25 milliseconds.

This stage will focus on finding relevant jobs quickly.

### Stage 2: Explainable Job Ranking

The second stage will evaluate the top 100 jobs and calculate a match score between 0 and 100.

The scoring weights will be:

• Required skills: 70%

• Preferred skills: 20%

• Semantic similarity: 10%

The system will identify the required skills that match the candidate's resume and the skills that are missing.

• The score will be based on required skills and preferred skills.

• Semantic similarity will help compare the meaning of the resume and job description.

• If a candidate is missing 50% or more of the mandatory skills then the maximum score will be limited to 49.

• The target ranking time will be less than 125 milliseconds.

• The overall target response time will be under 150 milliseconds at p95.

## 2. Canonical Skill Taxonomy Design

The system will use a canonical skill taxonomy to keep skill names consistent. Different names for the same skill will be converted into one standard name. This process is called skill normalization.

Examples of skill aliases:

• Vue3 / Vue.js → vue

• scikit-learn / sklearn → scikit-learn

• Postgres / PostgreSQL → postgresql

• JS / JavaScript → javascript

• TS / TypeScript → typescript

• Py / Python3 → python

• ReactJS / React.js → react

• NodeJS / Node.js → node.js

• Mongo / MongoDB → mongodb

• K8s / Kubernetes → kubernetes

Skills will be divided into two groups:

• Mandatory skills are the skills required for a job. They will have a weight of 70%.

• Nice-to-have skills are additional skills that can improve a candidate's match. They will have a weight of 20%.

• Semantic similarity will have a weight of 10%.

The system will store mandatory and preferred skills separately. This will help identify missing required skills and explain the match score clearly.

## 3. Explainable API JSON Contract

In Week 3 the system will use FastAPI to return a clear JSON response. The response will show the match score and explain why a candidate matches a particular job.

Example API response:

```json
{
  "candidate_id": "C001",
  "job_id": "J001",
  "score": 76,
  "matched_required": [
    "python",
    "sql",
    "machine learning"
  ],
  "missing_required": [
    "docker"
  ],
  "score_breakdown": {
    "required_skills": {
      "weight": 70,
      "matched": 3,
      "total": 4,
      "contribution": 52.5
    },
    "preferred_skills": {
      "weight": 20,
      "matched": 3,
      "total": 4,
      "contribution": 15
    },
    "semantic_similarity": {
      "weight": 10,
      "similarity": 0.8,
      "contribution": 8
    },
    "uncapped_score": 75.5,
    "mandatory_missing_ratio": 0.25,
    "cap_applied": false,
    "final_score": 76
  },
  "model_version": "resume-matcher-v1.0",
  "matching_mode": "hybrid",
  "upskilling_tip": "Learn Docker to improve your suitability for this job."
}
```
   
In this example the candidate matches 3 out of 4 required skills. Docker is the missing skill. The calculated score is 75.5 which is rounded to 76. The score cap is not applied because only 25% of the mandatory skills are missing.

The API will also provide an upskilling tip to help candidates understand which skills they can improve.

## 4. Anti-Leakage, Fairness and Fallback

### Data Leakage Prevention

The system will use chronological data splitting to prevent future information from entering the training process.

• January to April data will be used for training.

• May data will be used for validation.

• June data will be used for testing.

• Random splitting will be avoided because it can mix past and future applications.

• Only information available at the time of application will be used.

• Where possible all applications from the same candidate will remain in the same data split.

This approach will help evaluate the model using a realistic timeline.

### Fairness

The system will focus on job-related skills and qualifications instead of personal characteristics.

• Gender will not be used for matching.

• Age will not be used for matching.

• City-based stereotypes will not be used.

• University or institution names will not affect the match score.

• Candidate names and photos will not be used for scoring.

These steps will help reduce unfair decisions during candidate matching.

### Fallback Strategy

The system will include a rule-based fallback in case the embedding model or learned model weights fail.

• The system will use the canonical skill taxonomy and skill-based inverted index.

• It will compare mandatory and preferred skills using fixed scoring rules.

• The same mandatory skill cap will be applied.

• If the embedding model is unavailable then semantic similarity will contribute zero to the score.

• The system will continue matching without depending on an LLM.

• The API will show matching_mode as rule_based when the fallback is active.

This approach will allow the system to continue basic matching even when an ML component is unavailable.

## Conclusion

The proposed system will provide fast and explainable resume-to-job matching. It will use a two-stage architecture and a standard skill taxonomy to improve matching quality. It will also consider data leakage and fairness during model development. A rule-based fallback will help maintain matching functionality when an ML component is unavailable.
