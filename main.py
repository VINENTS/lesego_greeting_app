
import flet as ft

def main(page: ft.Page):
    page.title = "Greeting App"

    user_name = ""

    name_field = ft.TextField(label="Enter your name")

    greeting_text = ft.Text("")

    async def continue_click(e):
        nonlocal user_name
        user_name = name_field.value.strip() if name_field.value else ""

        if not user_name:
            dialog = ft.AlertDialog(
                title=ft.Text("Name required"),
                content=ft.Text("Please enter your name."),
            )
            page.show_dialog(dialog)
        else:
            await page.push_route("/greeting")

    async def back_click(e):
        await page.push_route("/")

    def route_change(e):
        page.views.clear()

        page.views.append(
            ft.View(
                route="/",
                controls=[
                    ft.Text("Welcome to the Greeting App", size=25),
                    name_field,
                    ft.Button("Continue", on_click=continue_click),
                ],
            )
        )

        if page.route == "/greeting":
            greeting_text.value = f"Hello, {user_name}!"

            page.views.append(
                ft.View(
                    route="/greeting",
                    controls=[
                        greeting_text,
                        ft.Button("Back", on_click=back_click),
                    ],
                )
            )

        page.update()

    page.on_route_change = route_change
    page.route = "/"
    route_change(None)

ft.run(main)
