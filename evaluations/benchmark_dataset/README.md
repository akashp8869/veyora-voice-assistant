# Benchmark Dataset

Each JSON file is a list of items. Each item has:

  - question           (string, required)
  - ground_truth       (string, required)
  - expected_contexts  (list of strings, optional)

Example JSON shape (an array of objects with those keys):

    [
      {"question": "...", "ground_truth": "...", "expected_contexts": ["..."]}
    ]

Run `python evaluations/ragas_eval.py` from `voice_assistant/` to score them.
