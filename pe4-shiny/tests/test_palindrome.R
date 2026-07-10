source("R/palindrome.R", local = TRUE)

stopifnot(digits_to_number(c(9, 1)) == 91L)
stopifnot(digits_to_number(c(1, 0, 1)) == 101L)
stopifnot(digits_to_number(c(0, 9, 9)) == 99L)

f2 <- factors_from_digits(c(9, 1, 9, 9), n_digits = 2L)
stopifnot(f2$left == 91L && f2$right == 99L)

f3 <- factors_from_digits(c(1, 0, 1, 9, 9, 9), n_digits = 3L)
stopifnot(f3$left == 101L && f3$right == 999L)

stopifnot(is_palindrome(9009L))
stopifnot(is_palindrome(101L * 101L))
stopifnot(!is_palindrome(123L * 456L))
stopifnot(is_palindrome(5L))

stopifnot(identical(default_digits(2L), c(9L, 1L, 9L, 9L)))
stopifnot(identical(default_digits(3L), c(1L, 0L, 1L, 9L, 9L, 9L)))

cat("All palindrome tests passed.\n")
