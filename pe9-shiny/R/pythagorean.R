MIN_LEG <- 1L

default_ab <- function() {
  c(3L, 4L)
}

hypotenuse_raw <- function(a, b) {
  sqrt(as.numeric(a)^2 + as.numeric(b)^2)
}

is_integer_hypotenuse <- function(a, b, tol = 1e-9) {
  c_val <- hypotenuse_raw(a, b)
  abs(c_val - round(c_val)) < tol
}

c_from_legs <- function(a, b) {
  as.integer(round(hypotenuse_raw(a, b)))
}

triplet_sum <- function(a, b) {
  if (!is_integer_hypotenuse(a, b)) {
    return(NA_integer_)
  }
  as.integer(a) + as.integer(b) + c_from_legs(a, b)
}

triplet_status <- function(a, b, target_sum = 1000L) {
  a <- as.integer(a)
  b <- as.integer(b)
  c_raw <- hypotenuse_raw(a, b)
  integer_c <- is_integer_hypotenuse(a, b)

  if (integer_c) {
    c_val <- c_from_legs(a, b)
    total <- a + b + c_val
  } else {
    c_val <- NA_integer_
    total <- NA_integer_
  }

  list(
    a = a,
    b = b,
    c_raw = c_raw,
    c = c_val,
    is_pythagorean = integer_c,
    sum = total,
    sum_ok = isTRUE(integer_c) && identical(total, as.integer(target_sum))
  )
}
