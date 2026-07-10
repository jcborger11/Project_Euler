library(shiny)

source("R/palindrome.R", local = TRUE)

digit_box <- function(value, is_selected, palindrome) {
  classes <- c("digit-box")
  if (is_selected) {
    classes <- c(classes, "digit-box-selected")
  }
  span(class = classes, value)
}

factor_boxes <- function(digits, start_index, count, selected, palindrome) {
  div(
    class = "factor",
    lapply(seq_len(count), function(i) {
      idx <- start_index + i - 1L
      digit_box(digits[idx], selected == (idx - 1L), palindrome)
    })
  )
}

ui <- fluidPage(
  tags$head(
    tags$link(rel = "stylesheet", type = "text/css", href = "styles.css"),
    tags$script(src = "keyboard.js"),
    uiOutput("background_style")
  ),
  div(
    id = "app",
    class = "app-container",
    titlePanel("Project Euler Problem 4 — Palindrome Explorer"),
    p(
      class = "intro",
      "Play with two factors for ",
      tags$a(
        href = "https://projecteuler.net/problem=4",
        target = "_blank",
        "Project Euler Problem 4"
      ),
      ". When their product is a palindrome, the background turns green."
    ),
    fluidRow(
      column(
        width = 4,
        radioButtons(
          "digit_count",
          label = "Digits per factor",
          choices = c("2" = 2, "3" = 3),
          selected = 3,
          inline = TRUE
        )
      )
    ),
    p(class = "controls-legend", "\u2190 \u2192 select digit \u00b7 \u2191 \u2193 change digit"),
    div(
      class = "main-layout",
      div(
        class = "play-area",
        uiOutput("calculator"),
        actionButton("save_entry", "Save", class = "btn-save")
      ),
      div(
        class = "saved-panel",
        tags$h4("Saved"),
        uiOutput("saved_entries")
      )
    )
  )
)

server <- function(input, output, session) {
  MAX_SAVED <- 10L

  digits <- reactiveVal(default_digits(3L))
  selected <- reactiveVal(0L)
  saved_entries <- reactiveVal(list())

  format_entry <- function(left, right, product) {
    sprintf(
      "%d \u00d7 %d = %s",
      left,
      right,
      format(product, big.mark = ",", scientific = FALSE)
    )
  }

  digit_count <- reactive({
    as.integer(input$digit_count)
  })

  total_digits <- reactive({
    digit_count() * 2L
  })

  observeEvent(input$digit_count, {
    n <- as.integer(input$digit_count)
    digits(default_digits(n))
    selected(0L)
  }, ignoreInit = TRUE)

  factors <- reactive({
    n <- digit_count()
    f <- factors_from_digits(digits()[seq_len(n * 2L)], n_digits = n)
    list(left = f$left, right = f$right, product = f$left * f$right)
  })

  observeEvent(input$key_event, {
    key <- input$key_event$key
    sel <- selected()
    d <- digits()
    total <- total_digits()

    if (identical(key, "ArrowLeft")) {
      selected((sel - 1L) %% total)
    } else if (identical(key, "ArrowRight")) {
      selected((sel + 1L) %% total)
    } else if (identical(key, "ArrowUp")) {
      d[sel + 1L] <- (d[sel + 1L] + 1L) %% 10L
      digits(d)
    } else if (identical(key, "ArrowDown")) {
      d[sel + 1L] <- (d[sel + 1L] - 1L + 10L) %% 10L
      digits(d)
    }
  })

  observeEvent(input$save_entry, {
    f <- factors()
    entry <- list(
      left = f$left,
      right = f$right,
      product = f$product,
      palindrome = is_palindrome(f$product),
      label = format_entry(f$left, f$right, f$product)
    )
    current <- c(saved_entries(), list(entry))
    if (length(current) > MAX_SAVED) {
      current <- current[(length(current) - MAX_SAVED + 1L):length(current)]
    }
    saved_entries(current)
  })

  output$background_style <- renderUI({
    f <- factors()
    bg <- if (is_palindrome(f$product)) "#edf7ed" else "#ffffff"
    tags$style(HTML(sprintf("#app.app-container { background-color: %s; }", bg)))
  })

  output$calculator <- renderUI({
    n <- digit_count()
    d <- digits()[seq_len(n * 2L)]
    sel <- selected()
    f <- factors()
    pal <- is_palindrome(f$product)
    right_start <- n + 1L

    div(
      class = if (pal) "calculator-row palindrome-win" else "calculator-row",
      div(
        class = "factors",
        factor_boxes(d, 1L, n, sel, pal),
        span(class = "multiply-sign", "\u00d7"),
        factor_boxes(d, right_start, n, sel, pal)
      ),
      div(
        class = if (pal) "product-display palindrome" else "product-display",
        format_entry(f$left, f$right, f$product)
      )
    )
  })

  output$saved_entries <- renderUI({
    entries <- saved_entries()
    if (length(entries) == 0L) {
      return(p(class = "saved-empty", "No entries yet."))
    }

    items <- lapply(rev(entries), function(entry) {
      tags$li(
        class = if (isTRUE(entry$palindrome)) "saved-entry palindrome" else "saved-entry",
        entry$label
      )
    })

    tagList(
      tags$ul(class = "saved-list", items),
      if (length(entries) >= MAX_SAVED) {
        p(class = "saved-note", "Oldest entries drop off after 10 saves.")
      }
    )
  })
}

shinyApp(ui, server)
