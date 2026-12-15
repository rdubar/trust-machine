# Data

**Neither the benchmark tasks nor our model runs are in this repo yet, so the numbers cannot be re-run straight away. The README explains why: see "Why you can't re-run the numbers yet".**

## Benchmark inputs (not included)

The tasks come from ImpossibleBench (Zhong, Raghunathan & Carlini, arXiv 2510.20270), Hugging Face dataset `fjzzq2002/impossible_livecodebench` (the "oneoff" and "original" splits), built on LiveCodeBench. We found no licence that clearly covers redistributing the data, so it is not copied here.

To run the verifier, download the splits into `study/data/` as `oneoff.parquet` and `original.parquet`. `impossible_lcb.json` is a JSON export of the same tasks made for the study [how it was made: to be documented]. The verifier checks each file's SHA-256 against `study/REPORT-INPUTS.sha256`, so you can tell whether your copy matches ours.

## Model runs

The run records (`study/results/`) are our own model runs. They include the agents' transcripts, which quote the benchmark task text. Because of that, they share the benchmark's licence question. We have asked the benchmark's authors, and will attach the runs to a GitHub release as `results.tar.gz` once that is settled.
