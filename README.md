# Python Learning Journey

> A public record of my process of learning Python — from basic syntax to building useful programs.
>
> **Learn → Practice → Build → Test → Improve.**

This repository documents my actual progress. It includes exercises, experiments, mistakes, and revisions. The goal is not to make every piece of code look perfect; the goal is to make learning visible.

---

## Quick Navigation

- [Learning Roadmap](#learning-roadmap)
- [Repository Structure](#repository-structure)
- [Learning Log](#learning-log)
- [How I Practice](#how-i-practice)

## Learning Roadmap

- [x] Basic syntax and input/output
- [x] Comparison operators and Boolean logic — initial practice
- [ ] Conditional statements (`if`, `elif`, `else`)
- [ ] Loops (`for`, `while`)
- [ ] Data structures (list, tuple, dictionary, set)
- [ ] Functions
- [ ] Error handling and debugging
- [ ] Object-oriented programming
- [ ] Small practical projects

*The checklist reflects topics explored, not mastery. I will update it as I gain a stronger understanding.*

## Repository Structure

| Folder | What you'll find |
|---|---|
| [basic/](./basic/) | Early Python fundamentals and basic exercises |
| [conditions/](./conditions/) | Comparison, Boolean logic, and condition-related practice |
| [control-flows/](./control-flows/) | Experiments with loops and program flow |

## Learning Log

<details>
<summary><strong>Comparison Logic — checking number ranges</strong></summary>

**File:** [conditions/comparison_logic.py](./conditions/comparison_logic.py)

A small exercise using comparison operators (`>`, `<`) and logical operators (`and`, `or`) to test a user-input number against two ranges.

**What I practiced**
- Converting user input with `float()`
- Comparing a value and storing Boolean results
- Combining conditions with `and` and `or`

**What I learned from reviewing the attempt**

The first range uses `and`, which is appropriate when both conditions must be true:

```python
masukan > 0 and masukan < 5
```

The second range currently uses `or`:

```python
masukan > 8 or masukan < 11
```

This condition is always true for any real number: values at or below 8 satisfy the second part, while values above 8 satisfy the first part. If the intention is to check whether a number is between 8 and 11, the logical operator should be `and`.

I am keeping this first attempt as part of the learning record rather than silently replacing it. Understanding why a condition behaves unexpectedly is part of the process.

</details>

## How I Practice

1. Learn one concept.
2. Write code myself before looking at a complete solution.
3. Test different inputs, including edge cases.
4. Review errors and identify the reason behind them.
5. Keep useful attempts and improve them over time.

---

**Status:** Learning in progress.

*This repository is a work in progress. Expect rough experiments — that's the point.*
