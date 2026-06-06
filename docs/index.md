# Introduction

PoseCameraView for Flet.

## Examples

```
import flet as ft

from pose_camera_view import PoseCameraView


def main(page: ft.Page):
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(

                ft.Container(height=150, width=300, alignment = ft.Alignment.CENTER, bgcolor=ft.Colors.PURPLE_200, content=PoseCameraView(
                    tooltip="My new PoseCameraView Control tooltip",
                    value = "My new PoseCameraView Flet Control",
                ),),

    )


ft.run(main)
```

## Classes

[PoseCameraView](PoseCameraView.md)
