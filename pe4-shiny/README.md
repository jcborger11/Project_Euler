# PE4 Palindrome Explorer

Keyboard-driven Shiny app for exploring products of two 3-digit numbers in the spirit of [Project Euler Problem 4](https://projecteuler.net/problem=4).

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
cd pe4-shiny && Rscript -e 'shiny::runApp(".")'
```

## Keyboard controls

| Key | Action |
|-----|--------|
| `←` / `→` | Move selection across all digit boxes (wraps at ends) |
| `↑` / `↓` | Increase or decrease the selected digit (wraps 9 ↔ 0) |

Use **Digits per factor** to switch between 2-digit and 3-digit mode. In 2-digit mode the app starts at `91 × 99` (the example from the problem statement). In 3-digit mode it starts at `101 × 999`. Switching modes resets the factors to that mode’s default.

Click **Save** to copy the current factors and product into the Saved panel on the right. You can keep adjusting with the arrow keys without losing saved entries. The list holds up to 10 entries in memory (newest at top); older entries drop off when you save an 11th.

Each digit is shown in its own box. The selected digit has a thicker border. The product appears on the right. When the product is a palindrome, the page background turns green.

## Run tests

```bash
cd pe4-shiny && Rscript tests/test_palindrome.R
```

## Related

Python solution scaffold: [`../problems/euler_0004.py`](../problems/euler_0004.py)

## Deploy to shinyapps.io

Same flow as [rcls-shiny](https://github.com/john-borger/Latin-Squares) (Latin Squares validator):

1. **Your machine** runs the app locally (`app.R` + `R/` + `www/`).
2. **`rsconnect::deployApp()`** bundles those files and uploads them to Posit’s servers.
3. **shinyapps.io** hosts the app at a public URL like `https://john-borger.shinyapps.io/pe4-palindrome-explorer/`.

Account setup is already done from the Latin Squares project (`john-borger` on shinyapps.io). To verify:

```r
rsconnect::accounts()
```

Deploy from this folder (`pe4-shiny/`):

```r
rsconnect::deployApp(".", appName = "pe4-palindrome-explorer")
```

After a successful deploy, update the app or redeploy with the same command — it overwrites the existing app on shinyapps.io.
