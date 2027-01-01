# Did the model see the right truck?

[Reading index](README.md) · [Retrieval notes](../docs/reading/dl-retrieval.md#rag) · [Try the cases in your browser](retrieval-check.html)

You ask “What color is the quarry truck in frame 42?” The system answers “Blue.”
Which part would you fix first?

In retrieval-augmented generation (RAG), a search returns records and a generator uses
the evidence it receives to answer. Here each record pairs a photo with a caption.
These are invented test cases. Only C matches both the vehicle and the frame.

![A shows a blue bus in frame 42. B shows a blue quarry truck in frame 41. C shows a yellow quarry truck in frame 42.](quarry-cards.svg)

The generator receives only the first image and its caption. Read each row from left
to right. Circle the first place where the evidence goes wrong.

| Query run | Saved top two IDs | Caption sent | Image sent | Answer |
|---|---|---|---|---|
| 1 | B, C | Truck, frame 41 | B | Blue |
| 2 | C, A | Truck, frame 42 | A | Blue |
| 3 | C, B | Truck, frame 42 | C | Blue |

<details>
<summary>Check your diagnosis</summary>

1. **Ranking.** C ranks second. The answer matches the available image, but it describes frame 41. Check whether the search respects the frame number.
2. **Image lookup.** C ranks first, yet the generator sees the bus. Compare the saved ID with the loaded image ID and revision. Fix the lookup before tuning search.
3. **Generation.** The caption and pixels agree. Replay the exact input and check whether the answer names the visible color. The evidence supports yellow.

</details>

## Would a better ranking fix all three answers?

For each run, take 1 divided by the rank of C, or zero if C is absent from the first
two results. Average those values to get mean reciprocal rank at two (MRR@2).
These are three equally weighted diagnostic runs of one question, so the average
describes this exercise only.

The scores are ½, 1 and 1. Their mean is 5/6. Yet **zero of three answers are correct**.
Swap B and C in run 1 and send C. MRR@2 rises to 1. You still need to observe the
new answer before counting it as correct.

Try a fresh list, A then B. The reciprocal rank is zero. If the generator guesses
yellow, the answer is correct but neither image supports it. Save the ranked IDs,
the actual image and caption, and the answer so a teammate can check all three.
