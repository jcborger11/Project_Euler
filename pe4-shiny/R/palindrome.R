digits_to_number <- function(d) {
  n <- length(d)
  powers <- 10^((n - 1L):0L)
  sum(as.integer(d) * powers)
}

is_palindrome <- function(x) {
  s <- as.character(as.integer(x))
  identical(s, paste(rev(strsplit(s, NULL)[[1]]), collapse = ""))
}

factors_from_digits <- function(digits, n_digits = 3L) {
  half <- as.integer(n_digits)
  left_digits <- digits[seq_len(half)]
  right_digits <- digits[seq_len(half) + half]
  list(
    left = digits_to_number(left_digits),
    right = digits_to_number(right_digits)
  )
}

product_from_digits <- function(digits, n_digits = 3L) {
  f <- factors_from_digits(digits, n_digits)
  f$left * f$right
}

default_digits <- function(n_digits) {
  if (n_digits == 2L) {
    c(9L, 1L, 9L, 9L)
  } else {
    c(1L, 0L, 1L, 9L, 9L, 9L)
  }
}
