#!/usr/bin/env python3
"""
Daily milestone execution script for RAG Agent 60-day automation.
This is referenced by the cron job. The cron job's LLM agent reads
PROGRESS.md and this file for the full procedure.
"""

DAILY_PROCEDURE = """
DAILY EXECUTION PROCEDURE (RAG Agent 60-day automation)
=======================================================

PROJECT: C:/Users/pulki/PycharmProjects/rag agent
REPO: https://github.com/Pulkit-5/RAG-Agent
TRACKER: PROGRESS.md (repo root)

STEP 1 - Read tracker:
  Read PROGRESS.md. Find the first milestone with status 'pending'.
  Failed milestones stay pending — never skip.
  If no pending milestones: report "All 60 complete — automation finished." and stop.

STEP 2 - Do genuine work:
  Implement, test, document, refactor, or improve for the pending milestone.
  Never manufacture changes just to create a commit.

STEP 3 - Test:
  Run relevant pytest before committing.

STEP 4 - Stage safe files only:
  git add only safe files. Never stage: .env*, *.db, *.sqlite, myenv/, venv/,
  .venv/, __pycache__/, chroma_db/, checkpoints.sqlite, .idea/workspace.xml.
  Grep staged files for sensitive patterns before committing.

STEP 5 - Commit:
  git commit with Conventional Commit: feat|fix|docs|test|refactor|chore(scope): description

STEP 6 - Push and verify:
  git push origin main
  Verify: compare local git rev-parse HEAD with remote origin/main hash.

STEP 7 - Update tracker:
  Edit PROGRESS.md: status=completed, date=IST today, commit hash, push status=verified.
  git commit + git push the tracker update.

STEP 8 - Deliver report:
  Report: completed milestone # + title, commit hash, push status (verified),
  next milestone # + title, IST timestamp.

STEP 9 - On failure:
  Mark milestone 'failed' in PROGRESS.md. Commit+push tracker. Report failure.
  Retry next day automatically.

SAFETY:
  - Never push .env, API keys, credentials, virtualenvs, cache, DB secrets.
  - Never overwrite/delete files without checking importance.
  - Never empty/artificial commits.
  - If PC was off: run once on return (catch_up). Never fabricate work or
    make multiple catch-up commits.
  - Stop after 60 successful executions.
"""

if __name__ == "__main__":
    print(DAILY_PROCEDURE)