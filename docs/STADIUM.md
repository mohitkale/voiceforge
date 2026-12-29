# Six to win

[Stadium vs booth](https://mohitkale.github.io/voiceforge/#stadium/hindi) · [Play all nine sketches](https://mohitkale.github.io/voiceforge/#comedy) · [Replay on Colab](https://colab.research.google.com/github/mohitkale/voiceforge/blob/main/notebooks/stadium.ipynb) · [Measurements](benchmarks/colab-stadium.json)

## Listen for the change of pace

In this fictional Hindi match India need six off the last ball. Start with **Stadium**, then select **Booth** to hear just the two commentators. The numbered buttons jump to each line. Try line four for the fielder’s leap and line five for the six.

The performance lasts 17.23 seconds. VoxCPM2 generated six lines from two synthetic Svara Hindi references. One early take repeated “और”. We rewrote the bowler’s call and retook the second commentator’s lines. The final script and the seeds for the six selected lines are in the [notebook](../notebooks/stadium.ipynb). The [balcony catch](https://mohitkale.github.io/voiceforge/#showcase/last-ball) remains available as a separate comic scene.

Both versions use the same timed dialogue. The speaking rate rises as the bowler runs in. A 280 ms handoff leaves space just before the winning call. The stadium version places a synthetic bat strike at 5.87 seconds and brings up the cheers around 11.13 seconds. We softened individual claps after the first listening pass and reduced the crowd level under the commentary. The [source notes](assets/AUDIO_SOURCES.md) credit the three public-domain effects.

The new call avoids the repeated word. The female commentator runs “आई आख़िरी” together, and “छक्का” can sound like “चक्का” even in the booth. Whisper misheard that word differently in the two versions. Judge the spoken line by ear.

## Around the grounds

We remixed all 18 [original calls](https://mohitkale.github.io/voiceforge/#match-day). Each regional pair has female and male presets reading the same line. These edits raise speed and pitch together by 3.5% or 5.5%, push the delivery forward at the six, and place the bat strike and cheers at different times for each recording. Use the link under the player to hear the same language without the effects or rate change.

## Nine quick conversations

The Svara v1 presets trade off between lines. The scripts were written in the languages shown below. English captions follow the intended joke. The timing of the last reply matters, so each scene uses short, explicit pauses.

| Sketch | Language | Turns | Length |
|---|---|---:|---:|
| [The gym membership](https://mohitkale.github.io/voiceforge/#comedy/telugu) | Telugu · తెలుగు | 3 | 5.88 s |
| [The smart watch](https://mohitkale.github.io/voiceforge/#comedy/tamil) | Tamil · தமிழ் | 3 | 6.47 s |
| [The silent alarm](https://mohitkale.github.io/voiceforge/#comedy/kannada) | Kannada · ಕನ್ನಡ | 3 | 7.08 s |
| [A light dinner](https://mohitkale.github.io/voiceforge/#comedy/marathi) | Marathi · मराठी | 4 | 9.87 s |
| [A sweet promise](https://mohitkale.github.io/voiceforge/#comedy/bengali) | Bengali · বাংলা | 3 | 6.93 s |
| [The missing samosas](https://mohitkale.github.io/voiceforge/#comedy/bhojpuri) | Bhojpuri · भोजपुरी | 3 | 6.74 s |
| [The family discount](https://mohitkale.github.io/voiceforge/#comedy/gujarati) | Gujarati · ગુજરાતી | 3 | 8.70 s |
| [The Wi-Fi password](https://mohitkale.github.io/voiceforge/#comedy/malayalam) | Malayalam · മലയാളം | 4 | 6.83 s |
| [Five minutes away](https://mohitkale.github.io/voiceforge/#comedy/punjabi) | Punjabi · ਪੰਜਾਬੀ | 3 | 6.45 s |

The two parts of the Malayalam password joke are very close together. The Marathi exchange leaves a beat before the paper bag punchline. Whisper looped on part of the Punjabi opening and the Malayalam closing line. Listening to both clips revealed no repeated passage. The player flags these transcripts and preserves the intended captions. The raw recognizer output is in the measurements.

## Run details

A single hosted Google Colab Tesla T4 generated the speech, mixed the audio and ran Whisper large-v3-turbo. VoxCPM2 used BF16 and 48 kHz synthesis. Svara used FP16 and SNAC at 24 kHz. The finished files are mono 24 kHz PCM16. We shortened long internal pauses to a 260 ms target for newly generated lines and shaped their levels before assembly. All 29 new files stayed below full scale.

Whisper transcribed the individual cues in both Hindi mixes and the nine sketches. For Bhojpuri we used a Hindi language hint. Automatic transcripts sometimes change spelling or miss a word. The earlier regional calls were remixed without another transcription pass. Local speakers can help judge the accent, joke and pronunciation. Include the player link and line number with feedback.

The measurements include the source hashes and mix settings. Render times count selected turns once. They exclude model loading, discarded takes, speech recognition and mixing. VoxCPM2 measures generation, while Svara also counts decoding and writing its source audio. The regional stadium edits reuse the previous recordings.

The selected Hindi turns took 72.8 seconds of model generation. The 29 Svara turns took 296.0 seconds. Peak GPU allocations were 5649 MiB for VoxCPM2 and 6518 MiB for Svara.
