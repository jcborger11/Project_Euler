# PE9 Pythagorean Triplet Explorer

Keyboard-driven Shiny app for exploring Pythagorean triples in the spirit of [Project Euler Problem 9](https://projecteuler.net/problem=9). Legs **a** and **b** can also be typed directly.

This is an exploratory toy — it does not compute or reveal the Project Euler answer.

## Requirements

- R (4.1+ recommended)
- Package: `shiny`

Install Shiny:

```r
install.packages("shiny")
```

## Run locally

From R, with working directory set to this folder:

```r
shiny::runApp(".")
```

Or from terminal:

```bash
cd pe9-shiny && Rscript -e 'shiny::runApp(".")'
```

## Controls

| Key / action | Effect |
|-----|--------|
| `←` / `→` | Select leg **a** or **b** (and focus that input) |
| `↑` / `↓` | Increase or decrease the selected leg by 1 (minimum 1) |
| Click / Tab into **a** or **b** | Type a value directly; Enter or blur commits |
| Type digits | Edit the focused leg (positive integers, minimum 1) |

**c** is computed from `a² + b² = c²` and cannot be edited directly.

The app flashes a red error when **c** is not an integer (not a Pythagorean triple), and another when **a + b + c ≠ 1000**. When both checks pass, the background turns green.

The app starts at `a = 3`, `b = 4` (the classic `3² + 4² = 5²` example from the problem statement).

## Run tests

```bash
cd pe9-shiny && Rscript tests/test_pythagorean.R
```

## Related

Python solution scaffold: [`../problems/euler_0009.py`](../problems/euler_0009.py)

Palindrome explorer (same pattern): [`../pe4-shiny/`](../pe4-shiny/)

## Deploy to shinyapps.io

```r
rsconnect::deployApp(".", appName = "pe9-pythagorean-explorer")
```
