# Scanner

Shared experiment log for Android and iOS. Start with [TASKS.md](TASKS.md). Each platform keeps its own reports so both can work in parallel.

## First checkout

    git clone https://github.com/sQKhanhs/Scanner.git
    cd Scanner
    git pull --ff-only

## Session workflow

1. Pull main and read TASKS.md and the other platform's latest report.
2. Run experiments in the platform checkout. Keep raw inputs and diagnostics in access-controlled storage outside this public repository.
3. Add a uniquely named aggregate JSON report under android/ or ios/ using example.json. Use a matching experiment ID for paired runs. Record the actual runtime, query source, index and ranking rule. Distinguish saved embedding replay from fresh device measurements.
4. Run python3 tools/check.py, review the staged diff and publish only authorized public changes. Use a codex/ branch for review. Update the task list when a comparison is ready.
5. Compare like-for-like runs. Aggregate count differences cannot identify which individual photos changed rank.

This repository does not synchronize machines automatically. Each active session fetches updates at the start of work. Keep the app repositories separate.

## Public data boundary

Only publish reviewed documentation, tools and approved aggregate counts. Exclude images, per-photo identifiers and results, embeddings, weights, indexes, private source, local paths, credentials and private storage URLs. Git ignore rules and the report validator are conveniences. Review every staged file.
