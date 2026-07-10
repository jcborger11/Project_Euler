source("R/pythagorean.R", local = TRUE)

stopifnot(identical(default_ab(), c(3L, 4L)))

stopifnot(is_integer_hypotenuse(3L, 4L))
stopifnot(c_from_legs(3L, 4L) == 5L)
stopifnot(triplet_sum(3L, 4L) == 12L)

stopifnot(!is_integer_hypotenuse(3L, 5L))

s <- triplet_status(3L, 4L)
stopifnot(s$is_pythagorean)
stopifnot(!s$sum_ok)
stopifnot(s$sum == 12L)

s513 <- triplet_status(5L, 12L)
stopifnot(s513$is_pythagorean)
stopifnot(!s513$sum_ok)
stopifnot(s513$sum == 30L)

stopifnot(MIN_LEG == 1L)

cat("All pythagorean tests passed.\n")
