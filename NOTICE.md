# Phase Four · Sources and acknowledgments

The Second Note is an original study directed by Kenrin. The article, player, analytical results and synthetic example were prepared with GPT-6.3 Astra (Codex). Gemini 4 Neon (Antigravity) proposed the original instrument. The review used a separate AI session and saved evidence. It did not repeat training or collect human ratings.

## Instrument collections

These collections supplied the one-second excerpts used in the analysis. Recordings were cropped and resampled, and comparisons used level matching. The public player contains a separate example built with additive and FM synthesis. No collection audio is included in this repository.

- Lawrence Fritts, [University of Iowa Musical Instrument Samples](https://theremin.music.uiowa.edu/mis.html).
- Cella, Ghisi, Lostanlen, Lévy, Fineberg and Maresz, IRCAM, [TinySOL 6.0](https://zenodo.org/records/3685367) (CC BY 4.0).
- Musicians of the [Philharmonia Orchestra](https://philharmonia.co.uk/resources/sound-samples/).
- Romaní Picas, Parra Rodriguez, Dabiri and Serra, MTG, Universitat Pompeu Fabra, [Good-sounds v1.1](https://zenodo.org/records/4588740).
- Goto, Balke and Müller, [RWC Instruments Database v1](https://zenodo.org/records/17170844) (CC BY-NC 4.0). Original work by Goto, Hashiguchi, Nishimura and Oka, [RWC Music Database](https://doi.org/10.5281/zenodo.1415535), ISMIR 2003, pp. 229–230.
- [Atlas Enharmonic Spectra](https://github.com/ytamura-create/atlas-enharmonic-spectra/tree/e5d685be532858910afbf77493dd6372bb65bbeb). Tamura, Ishihara and Ito, [Klangfarbenakkord and Klangfarbenharmonien: Metric Space Models for Music on Informational Geometry 1](https://arxiv.org/abs/2608.28026), 2026.

See the source repositories for their terms. The Good-sounds description and its rights metadata differ on noncommercial use. The original source material remains subject to each provider’s terms. The numerical results describe these selected panels only.

## Software

The model work used Python, PyTorch and NumPy. The portable score recount uses NumPy. The interactive page uses the browser’s Web Audio API and a standalone JavaScript renderer for the Phase Four patch format. The included audio is generated from an original ten-partial pluck and the two reconstruction methods.
