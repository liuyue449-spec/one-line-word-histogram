# one-line-word-histogram

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/liuyue449-spec/one-line-word-histogram/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/liuyue449-spec/one-line-word-histogram/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that turns stdin into a top-10 word-frequency bar chart:
tokenize, count, rank and render — a whole text-analysis job in a single
expression, using only the standard library.

```python
print('\n'.join(f'{w:>12} {"#"*n} {n}' for w,n in __import__('collections').Counter(__import__('re').findall(r'\w+',__import__('sys').stdin.read().lower())).most_common(10)))
```

Feed it any text and it answers with the ten most common words, each with a
bar and an exact count:

```text
         the ##### 5
       quick ### 3
         fox ### 3
```

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the one-liner above to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set). To try the line itself:

```sh
echo "the quick brown fox jumps over the lazy dog the dog barks" | python3 -c "$(cat /output/entry.txt)"
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=liuyue449-spec&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
