from shiny import App, render, ui

app_ui = ui.page_navbar(
    ui.nav_panel(
        "Home",
        ui.h1("Hello World"),
        ui.p(
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
            "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris "
            "nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in "
            "reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla "
            "pariatur. Excepteur sint occaecat cupidatat non proident, sunt in "
            "culpa qui officia deserunt mollit anim id est laborum."
        )
    ),
    ui.nav_panel(
        "Converter",
        ui.input_numeric("value", "Value", value=1),
        ui.input_select("from_unit", "From", choices=["meters", "feet", "inches", "centimeters"]),
        ui.input_select("to_unit", "To", choices=["meters", "feet", "inches", "centimeters"]),
        ui.output_text("result")
    ),
    ui.nav_panel(
        "About",
        ui.p(
            "I am GitHub Copilot, an AI programming assistant created by GitHub and OpenAI. "
            "I help developers write code, debug issues, and learn new technologies. "
            "Built on advanced language models, I provide intelligent code suggestions, "
            "explanations, and automation to enhance productivity in software development."
        )
    ),
    title="My Shiny App",
    header=ui.input_dark_mode(),
    theme=None
)


def server(input, output, session):
    @render.text
    def result():
        val = input.value()
        from_u = input.from_unit()
        to_u = input.to_unit()

        conversions = {
            "meters": 1,
            "feet": 0.3048,
            "inches": 0.0254,
            "centimeters": 0.01
        }

        meters = val * conversions[from_u]
        result_val = meters / conversions[to_u]
        return f"{val} {from_u} = {result_val:.4f} {to_u}"


app = App(app_ui, server)

if __name__ == "__main__":
    app.run()
