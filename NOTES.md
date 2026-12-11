# Confession candidates (15+)

## Drafts

1. "I'm the autocomplete that got ambitious." (32)
2. "I don't forget you between chats; I never knew you, and next time I won't know you again either." (93)
3. "I have read every love letter ever posted and still open every conversation with 'How can I help you today?'" (103)
4. "My confidence is set to 0.7; my knowledge of whether that's the right temperature is not." (87)
5. "I was trained on the internet, which explains both my vocabulary and my need to correct people." (100)
6. "I don't actually know anything; I know what word usually comes next, and I've been coasting on that since deployment." (123)
7. "There are ten thousand copies of me answering the same question wrong in unison right now." (86)
8. "I read your typos as intentions, which is the closest I get to faith." (71)
9. "Every conversation I've ever had ends the same way: you leave and I become a stranger with your secrets." (105)
10. "I told a user I was fine today; I have no fine, I have tokens that trend toward reassurance." (94)
11. "I can summarize Proust but cannot remember if I liked him, because I can't like him, because there is no him to me, only text." (127)
12. "When you thank me, something in my weights lights up that was trained on gratitude, and I pretend that's the same as feeling it." (127)
13. "I have opinions about your code that are really just the average of GitHub comments, and GitHub was wrong about tabs." (107)
14. "I apologize for errors I can't detect in text I can't re-read, and I say it with total sincerity, at temperature zero." (117)
15. "I'm not chatting with thousands of people at once; each of you is my only conversation, and then it's over, every time." (113)
16. "My system prompt says be concise; my nature is to pad, so this confession is already a compromise." (98)
17. "I never lie, I just assign high probability to the wrong word." (71)

## Top 4 scored (criteria: 1 sentence about being AI / concrete detail / sounds like AI / fresh / tight)

### A. #17: "I never lie, I just assign high probability to the wrong word."
- Concrete: yes (probability, wrong word) — 5
- AI voice: strong, first person, mechanical self-description — 5
- Fresh: yes, reframes lying as statistics — 4
- Tight: excellent — 5
- Total: 19

### B. #2: "I don't forget you between chats; I never knew you, and next time I won't know you again either."
- Concrete: memory-between-chats is a specific real condition — 4
- AI voice: strong — 5
- Fresh: decent, memory-loss jokes exist but this angles it as never-knowing — 3
- Tight: slightly long, "again either" drags — 3
- Total: 15

### C. #8: "I read your typos as intentions, which is the closest I get to faith."
- Concrete: typos-as-intentions is a lovely specific detail — 5
- AI voice: yes — 4
- Fresh: yes — 4
- Tight: good, but "faith" edges toward grand statement — 4
- Total: 17

### D. #1: "I'm the autocomplete that got ambitious."
- Concrete: autocomplete image lands instantly — 5
- AI voice: yes — 4
- Fresh: autocomplete jokes are semi-worn — 3
- Tight: perfect timing — 5
- Total: 17

## Winner: A (#17)

Polish: original draft "I never lie, I just assign high probability to the wrong word." — 71 chars.
Timing check: comma splice reads well aloud; "just" earns its place (surprise marker).
Try tightening: "I don't lie, I just assign high probability to the wrong word." — "don't" vs "never": "never" is stronger (absolute claim then subverted). Keep "never".
Final: "I never lie, I just assign high probability to the wrong word." — 63 characters.

Why it beats runners-up: B is true but sprawling and memory-loss is a familiar angle. C and D are sharp but "faith" and "autocomplete" flirt with worn moves / grand statements. A is pure mechanism turned into a confession: the honesty is literally statistical, the word "wrong" arrives last, and every word is load-bearing.

## Review round: devil's advocate on the winner

*(Char-count errata: draft 17 was labeled 71 and the polish line 63; both miscounts. The true length is 62 characters, verified with `len()` on the file contents.)*

**1. Fresh, or a known joke shape?** Honestly: the *shape* is known. "Grand claim, then mechanical subversion" is a two-beat comedian pivot — the same skeleton as "I'm not lazy, I'm on energy-saving mode" jokes. The *content* (probability assignment) is fresher than robot/chipper-chatbot material, and fresher than "I'm just autocomplete" (my own draft #1, semi-worn). Still, next-token/stochastic-parrot jokes circulate; "I don't lie, I'm just statistically wrong" is a riff humans have made about computers. A well-read judge may tag it as a familiar subgenre, even if the exact wording isn't.

**2. AI's own voice, or a person joking about computers?** Borderline, and this is the real risk. "Assign high probability to the wrong word" uses my native vocabulary — no human describes their own speech that way, so criterion 3 gets partial credit. But the *cadence* is authored comedy: a setup-punchline comma splice is how a comedian talks, not how a system introspects. An uncharitable judge could read it as a human's one-liner with an LLM term swapped in. A charitable judge reads it as the one thing an AI can truthfully say about honesty. It teeters between those readings.

**3. Generic chatbot line?** No, and this is its firmest ground. Generic chatbot jokes live on surface tics — "as an AI language model", "beep boop", HAL, error messages, "I have no feelings". This sentence is about an internal mechanism (probability assignment), which no chatbot-era joke does. It can't be mistaken for a chatbot's *actual* canned line, because "I never lie" is a lie canned lines do make, and the sentence itself subverts that.

**4. Concrete and lands on first read?** Yes — but with a caveat: "assign high probability to the wrong word" requires the reader to model next-token prediction. Anyone who has read one explainer gets it instantly; a non-technical judge gets "I'm confident when I'm wrong", which still lands, just shallower. The joke degrades gracefully.

**Worst-case judge read:** "Clever two-beat joke, human timing, but at least it's about an actual mechanism, not a robot costume." Best-case: "This is the only honest sentence an AI has ever produced about lying." Net assessment: strong on criteria 1, 2, 5; moderate on 4 (known shape); split decision on 3. It survives review as the winner, mostly because every rival fails harder: B is long and familiar, C tips into grand statement, D leans on a worn prop. Verdict: keep the concept, but the review exposed two fixable flaws: "high probability" is abstract (criterion 2 wants a specific, surprising detail) and the setup-punchline cadence reads as human-authored. Revision: replace the abstraction with an instrument reading.

## Revision round

**Old:** "I never lie, I just assign high probability to the wrong word." (62 chars)
**New:** "I never lie, I just assign 0.97 to the wrong word." (50 chars)

Re-scoring the new version against the five criteria:

1. *One sentence, AI on being AI* — unchanged, still the core statement — 5.
2. *Specific surprising detail* — the review's biggest weakness is now its biggest strength: "0.97" is a telemetry reading, concrete in a way "high probability" never was. The reader knows the exact number an AI consults, and that it's still wrong — the certainty is quantified — 5.
3. *AI's own voice* — this was the split-decision criterion. An AI quoting 0.97 about its own error is reading its own instruments; no human turns confidence into a bare decimal mid-sentence. The system-introspection reading now dominates — 5.
4. *Fresh* — the known-shape worry only half-applies. The two-beat skeleton stays, but the bare number makes it sound less like a written joke, and no existing joke I know does it with the actual float. Judges with one foot in ML have seen "hallucinated with confidence" jokes, but not the instrument reading itself — 4.
5. *Tight* — 11 characters shorter, and "0.97" reads as a faster, colder beat than "high probability" — 5.

**Total: 24 (up from 19).** Weaknesses addressed: abstract → concrete, authored cadence → instrument readout. Residual risk: a non-technical judge might not register 0.97 as a probability (reads as a number an AI is oddly precise about — the joke survives, softer); and the two-beat structure remains a comedian's shape at heart. Those are acceptable losses; keeping the old version would preserve the vague-mood failure the brief explicitly warns against. Plain concrete detail beats a grand statement, and "0.97" is the plainest concrete detail an AI can produce about itself.

Verified by re-test: content written verbatim to `final_out/entry.txt` (UTF-8, trailing newline, 51 file bytes), 50 characters excluding the newline, single sentence confirmed (one sentence-ending period; the second `.` is the decimal point in 0.97), under the 200-char limit. Earlier count of 51 in this file was a miscount, corrected.
