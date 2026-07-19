library(shiny)

source("R/pythagorean.R", local = TRUE)

leg_input <- function(id, value, is_selected) {
  classes <- c("value-box", "leg-input")
  if (is_selected) {
    classes <- c(classes, "value-box-selected")
  }

  tags$input(
    id = id,
    type = "number",
    class = paste(classes, collapse = " "),
    min = MIN_LEG,
    step = 1,
    value = value,
    `data-leg-id` = id
  )
}

c_value_box <- function(value) {
  span(class = "value-box value-box-readonly", value)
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
    titlePanel("Project Euler Problem 9 — Pythagorean Triplet Explorer"),
    p(
      class = "intro",
      "Explore legs ",
      tags$em("a"),
      " and ",
      tags$em("b"),
      " for ",
      tags$a(
        href = "https://projecteuler.net/problem=9",
        target = "_blank",
        "Project Euler Problem 9"
      ),
      ". ",
      tags$span(
        class = "intro-no-break",
        tags$em("c"),
        " is computed from ",
        tags$span(class = "math", "a\u00b2 + b\u00b2 = c\u00b2"),
        "."
      ),
      " Find a Pythagorean triple whose sum is 1000."
    ),
    p(
      class = "controls-legend",
      "\u2190 \u2192 select leg \u00b7 \u2191 \u2193 step \u00b7 or type a / b"
    ),
    div(
      id = "triplet-row",
      class = "triplet-row",
      leg_input("leg_a", default_ab()[1L], is_selected = TRUE),
      span(class = "equation-sign", "\u00b2 +"),
      leg_input("leg_b", default_ab()[2L], is_selected = FALSE),
      span(class = "equation-sign", "\u00b2 ="),
      uiOutput("c_box", inline = TRUE)
    ),
    uiOutput("equation_display"),
    uiOutput("error_panel")
  )
)

server <- function(input, output, session) {
  ab <- reactiveVal(default_ab())
  selected_leg <- reactiveVal(0L)
  flash_nonce <- reactiveVal(0L)

  status <- reactive({
    vals <- ab()
    triplet_status(vals[1L], vals[2L])
  })

  bump_flash <- function() {
    flash_nonce(flash_nonce() + 1L)
  }

  sync_leg_inputs <- function(
    vals = ab(),
    sel = selected_leg(),
    win = isTRUE(status()$sum_ok),
    focus = TRUE
  ) {
    session$sendCustomMessage(
      "pe9_sync",
      list(
        a = vals[1L],
        b = vals[2L],
        selected = sel,
        win = win,
        focus = isTRUE(focus)
      )
    )
  }

  apply_leg_value <- function(index, raw) {
    if (is.null(raw) || identical(raw, "") || is.na(raw)) {
      return(invisible(NULL))
    }
    parsed <- suppressWarnings(as.integer(raw))
    if (is.na(parsed)) {
      return(invisible(NULL))
    }
    parsed <- max(MIN_LEG, parsed)
    vals <- ab()
    if (identical(vals[index], parsed)) {
      return(invisible(NULL))
    }
    vals[index] <- parsed
    ab(vals)
    bump_flash()
  }

  observeEvent(input$key_event, {
    key <- input$key_event$key
    vals <- ab()
    sel <- selected_leg()

    if (identical(key, "ArrowLeft")) {
      selected_leg((sel - 1L) %% 2L)
      sync_leg_inputs(vals = vals, sel = selected_leg())
    } else if (identical(key, "ArrowRight")) {
      selected_leg((sel + 1L) %% 2L)
      sync_leg_inputs(vals = vals, sel = selected_leg())
    } else if (identical(key, "ArrowUp")) {
      vals[sel + 1L] <- vals[sel + 1L] + 1L
      ab(vals)
      bump_flash()
      sync_leg_inputs(vals = vals, sel = sel)
    } else if (identical(key, "ArrowDown")) {
      vals[sel + 1L] <- max(MIN_LEG, vals[sel + 1L] - 1L)
      ab(vals)
      bump_flash()
      sync_leg_inputs(vals = vals, sel = sel)
    }
  })

  observeEvent(input$leg_select, {
    sel <- as.integer(input$leg_select)
    if (!is.na(sel) && sel %in% c(0L, 1L)) {
      selected_leg(sel)
      sync_leg_inputs(focus = FALSE)
    }
  }, ignoreInit = TRUE)

  observeEvent(input$leg_a_commit, {
    apply_leg_value(1L, input$leg_a_commit)
    sync_leg_inputs(focus = FALSE)
  }, ignoreInit = TRUE)

  observeEvent(input$leg_b_commit, {
    apply_leg_value(2L, input$leg_b_commit)
    sync_leg_inputs(focus = FALSE)
  }, ignoreInit = TRUE)

  output$background_style <- renderUI({
    st <- status()
    bg <- if (isTRUE(st$sum_ok)) "#edf7ed" else "#ffffff"
    tags$style(HTML(sprintf("#app.app-container { background-color: %s; }", bg)))
  })

  output$c_box <- renderUI({
    st <- status()
    c_display <- if (isTRUE(st$is_pythagorean)) {
      as.character(st$c)
    } else {
      sprintf("%.4f", st$c_raw)
    }
    c_value_box(c_display)
  })

  output$equation_display <- renderUI({
    st <- status()
    win <- isTRUE(st$sum_ok)

    if (!isTRUE(st$is_pythagorean)) {
      main_text <- sprintf(
        "%d\u00b2 + %d\u00b2 = %.4f",
        st$a,
        st$b,
        st$c_raw
      )
      sum_text <- "sum undefined (c is not an integer)"
    } else {
      main_text <- sprintf(
        "%d\u00b2 + %d\u00b2 = %d",
        st$a,
        st$b,
        st$c
      )
      sum_text <- sprintf("a + b + c = %d", st$sum)
    }

    div(
      class = if (win) "equation-display win" else "equation-display",
      div(class = "equation-main", main_text),
      div(class = "equation-sum", sum_text)
    )
  })

  output$error_panel <- renderUI({
    st <- status()
    nonce <- flash_nonce()
    # Alternate flash-0 / flash-1 so the class *changes* each bump and CSS
    # restarts the animation (same class name alone does not replay).
    flash_class <- if (nonce > 0L) {
      paste("error-banner", if (nonce %% 2L == 0L) "flash-0" else "flash-1")
    } else {
      "error-banner"
    }

    banners <- list()

    if (!isTRUE(st$is_pythagorean)) {
      banners <- c(
        banners,
        list(
          div(
            class = flash_class,
            sprintf(
              "c = \u221a(%d\u00b2 + %d\u00b2) \u2248 %.4f is not an integer \u2014 not a Pythagorean triple",
              st$a,
              st$b,
              st$c_raw
            )
          )
        )
      )
    }

    if (isTRUE(st$is_pythagorean) && !isTRUE(st$sum_ok)) {
      banners <- c(
        banners,
        list(
          div(
            class = flash_class,
            sprintf("a + b + c = %d \u2260 1000", st$sum)
          )
        )
      )
    }

    if (length(banners) == 0L) {
      return(NULL)
    }

    div(class = "error-panel", banners)
  })
}

shinyApp(ui, server)
