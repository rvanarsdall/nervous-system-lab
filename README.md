# Nervous System Lab

A separate React + TypeScript + Vite study site for BYU–Idaho BIO 264 Exam 4. BYU navy and blue, small study groups, Rob Clone audio, identification and spelling practice.

## Coverage

- Every one of the 159 bulleted checklist entries maps to a lesson in `src/data/checklist-coverage.json`.
- 160 lessons (the checklist entries plus a retina overview), in 32 groups of 2–8 terms.
- 314 course image views. Quiz mode uses only individually reviewed views with image-specific pins and concealed printed labels.
- Ten overview/content terms use definition prompts rather than an ambiguous pin: meninges, olfactory nerve overview, aqueous humor, vitreous humor, endoneurium, horns, columns, corpora quadrigemina, auditory ossicles, and semicircular canals.
- Endoneurium is on the checklist but has no separate course-menu image. Its lesson states that limitation instead of inventing a specimen target.
- All images come from the original BYU nervous system and special senses labs. No outside image search or supplemental specimens.
- 160 generated MP3 lessons in Rob Clone, with eleven_v3 expressive delivery and speed 1.12. Playback offers 0.75–3× and preserves pitch.

## Run

```sh
npm ci
npm test
npm run dev
npm run build
```

GitHub Pages uses a hash router, so study links open directly without server routing rules:

- `#/groups`
- `#/group/brain-wraps/learn`
- `#/group/brain-wraps/watch`
- `#/group/brain-wraps/quiz`
- `#/review`

Cranial nerve lessons, dropdown answers, feedback and results show Roman numerals I–XII (including optic and vestibulocochlear nerve views in the eye and ear groups). Spelling rounds use a separate Roman numeral field, which must be exact; the two-letter allowance applies only to the nerve name.

Recognition uses a dropdown. Spelling accepts up to two inserted, deleted, or substituted letters after removing spaces, capitalization and punctuation. Another target's exact name is rejected even if close. Anatomical synonyms are explicitly listed. The checklist's spelling mistakes are mapped to standard names; “eardrum” is deliberately not an accepted answer for tympanic membrane.

Progress is local to the browser and separate from Muscle Lab. It records recall attempts, not exam mastery. Missed-question retries retain the same image.

## Sources and assets

The original manual, Exam 4 checklist PDF, source menu JSON, introductory definitions and descriptions are recorded in `scripts/source`. Each image retains its original BYU URL in lesson metadata; images are served locally for reliable practice. Existing embedded credits are retained in source files. Quiz-only CSS masks hide printed labels; GIFs have separate frozen quiz frames while the original animation remains available for learning. Course images retain their original ownership and underlying licenses; this project does not claim ownership of them.

Content scripts are in `scripts`. `prepare-sources.py` downloads only explicitly listed BYU menu assets; `build-content.py`, `review-images.py`, and `finalize-content.py` prepare the initial dataset, with the checked-in lesson JSON as the reviewed source of truth. Do not regenerate pins over manual corrections without reviewing the changes. `generate-audio.mjs` reads local ElevenLabs configuration and skips existing clips; it never stores API keys in this repository.

Deployment: `.github/workflows/pages.yml` runs tests and build, uploads `dist`, waits for artifact metadata visibility, and deploys to GitHub Pages.
