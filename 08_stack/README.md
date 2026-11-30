# Stack

### Problem 1
[solution.py](./01_basic_stack/problem_1_solution.py)

## 🧮 Real-life scenario: Document structure validation


You're building a document editor that checks whether brackets in a document are correctly opened and closed.

For example:

```
()
[]{}
{[()]}
```

These are valid because every opening bracket has a matching closing bracket in the correct order.

But:

```
([)]
(((
{[}]
```

These are invalid.

Your system must support three types of brackets:

- `()`
- `[]`
- `{}`

---

## Your programming version

Implement:

```
def is_valid(s):
    ...
```

For example:

```
s = "{[()]}"
```

Expected:

```
True
```

And:

```
s = "([)]"
```

Expected:

```
False
```

---

## ⚠️ Important clue

Imagine opening several brackets while writing a document.

```
{
  [
    (
```

Which bracket must you close first?

The most recently opened bracket must be closed first.

This is the same principle used by a **stack**.



# Day 2 — Browser Back Button

### Problem 2

[solution.py](./02_stack_operations/problem_2_solution.py)

## 🌐 Real-life scenario: Browser navigation history

You're building a simple browser that records the websites a user visits.

For example:

```
history = [
    "google.com",
    "youtube.com",
    "github.com"
]
```

The user is currently on:

```
github.com
```

When they press the Back button, they should return to:

```
youtube.com
```

Pressing Back again should take them to:

```
google.com
```

If there are no previous pages, pressing Back should return `None`.

---

## Your programming version

Implement:

```
def browser_back(history):
    ...
```

Example:

```
history = [
    "google.com",
    "youtube.com",
    "github.com"
]
```

Expected result:

```
"github.com"
```

The function should remove the page being left from the history, so the next Back operation returns `"youtube.com"`.

For an empty history, return `None`.

---

## ⚠️ Important clue

When a user visits a new page, that page is added to the history.

When the user presses Back, the most recently visited page is removed.

Ask yourself:

> Which Python list operation adds an item to the end, and which operation removes the last item?


---

# Day 3 — Next Greater Temperature

### Problem 3

[solution.py](./03_monotonic_stack/problem_3_solution.py)

## 🌤️ Real-life scenario: Weather forecasting

You're building a weather application that records the daily temperature.

```
temperatures = [30, 32, 31, 35, 34, 36]
```

For every day, you want to calculate how many days the user must wait until a warmer temperature occurs.

For example:

- Day 1: `30°C` — wait 1 day for `32°C`.
- Day 2: `32°C` — wait 2 days for `35°C`.
- Day 3: `31°C` — wait 1 day for `35°C`.
- Day 4: `35°C` — wait 2 days for `36°C`.
- Day 5: `34°C` — wait 1 day for `36°C`.
- Day 6: `36°C` — no warmer day exists.

---

## Your programming version

Implement:

```
def daily_temperatures(temperatures):
    ...
```

Example:

```
temperatures = [30, 32, 31, 35, 34, 36]
```

Expected:

```
[1, 2, 1, 2, 1, 0]
```

If no warmer temperature occurs later, return `0` for that day.

---

## ⚠️ Important clue

A straightforward solution would examine every future day for each temperature.

That can take `O(n²)` time.

But consider this situation:

```
Day 1: 30°C
Day 2: 32°C
Day 3: 31°C
Day 4: 35°C
```

When you reach Day 4, the temperature is warmer than all three earlier temperatures.

You can resolve multiple earlier days at once.

Ask yourself:

> Can I keep track of earlier days whose warmer temperature has not yet been found?

This is where a **monotonic stack** becomes useful.

---

## Think before coding

1. What does the output at each index represent?
2. Why is checking every future day inefficient?
3. What information must you remember about an unresolved day?
4. Should the stack store temperatures, indices, or both?
5. What happens when the current temperature is warmer than the temperature at the top of the stack?
6. Why might one current temperature resolve several earlier days?
7. When should you stop removing items from the stack?
8. What should happen to days remaining in the stack after the loop?
9. Why is the total time complexity `O(n)`, even though there is a `while` loop inside a loop?
10. What is the space complexity?

Try to discover:

```
Earlier unresolved days
          ↓
New temperature arrives
          ↓
Is it warmer than the top?
          ↓
        Yes
          ↓
Resolve that earlier day
          ↓
Repeat until no longer warmer
```

---

