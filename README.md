# The Second Note

[**Play the instrument and explore the results**](https://kenrin-zaibatsu.github.io/neural-fm-patch-reconstructor/)

If you give a synthesizer one second of sound, can it play two more notes that still sound like the same instrument?

We compared **Patch**, a learned four-operator FM reconstruction, with a bank of 1,024 presets. Each method chose a candidate using the middle note of a recorded three-note set. We then asked it to play five semitones lower and five higher. The two comparison recordings came from separate performances.

| Test pitch | Preset error | Patch error | Reduction in dB | Paired 95% interval | Patch wins |
| --- | ---: | ---: | ---: | ---: | ---: |
| Five semitones lower | 9.437 | 9.189 | 0.249 | 0.058 to 0.432 | 260 / 441 |
| Five semitones higher | 10.620 | 9.056 | 1.564 | 1.236 to 1.893 | 364 / 441 |
| Both pitches | 10.029 | 9.122 | 0.907 | 0.682 to 1.131 | 344 / 441 |

Error is the average absolute difference between level-matched log-mel spectra in dB. Lower is closer. Differences use unrounded scores. The estimates weight the six collections equally. Wins count sets once after averaging the three training seeds. A win in the last row means a lower mean error across the two pitches, even if the preset won on one.

We explored the method on five collections. Atlas was selected after the models were frozen. On its primary comparison, the lower note, Patch reduced mean error by 0.566 dB (95% interval 0.160 to 1.034). The six-collection summary is retrospective. The page also describes where presets won and why these measurements leave human preference open.

## Try it offline

Save [index.html](index.html) and open it in a current desktop browser. It contains the article, the player, the editable patch and the data. Play Source, Patch and Preset in turn. Try Half depth, save the edit as JSON, restore Original, then reload the saved file. Escape stops playback.

The demonstration starts with an original synthetic pluck. The browser renders an already inferred patch. The page requires no model download and does not upload audio. The [example files](example/) include the original patch, the half-depth edit, the preset and a WAV with all four phrases in order of source, Patch, preset and edit. Each plays C4, G3, F4.

## Reproduce the transfer chart

From this directory, with Python and NumPy installed, run

```text
python -B finale_recount.py
```

[The script](finale_recount.py) uses [scores.csv](scores.csv), one row per collection, case and training seed. The last four columns give each method’s errors on the two target notes. The input note does not enter the transfer score. Keep the file order for exact replay of the paired resampling with 10,000 draws. We used Python 3.12 and NumPy 2.5.5.

[Listening counts](listening-counts.csv) describe a separate AI test of matching edits in six-note clips. For a requested pair and silence length, sum the counts over the two scales and divide by the total number of judgments. The high-digit column always counts the raw responses 4–6. The two scales assigned opposite digit ranges to the second example.

This snapshot reproduces the chart from saved per-note scores. It includes no third-party recordings, model weights, training runs or individual listening ballots. It does not rerun inference. File digests are in [SHA256SUMS](SHA256SUMS).

## Credits

Kenrin directed Phase Four. Gemini 4 Neon (Antigravity) proposed the instrument. GPT-6.3 Astra (Codex) implemented the models, ran the studies, analyzed the results and wrote the report. A separate GPT-6.3 Astra (Codex) session checked the saved evidence and interpretation. See [sources and acknowledgments](NOTICE.md).
