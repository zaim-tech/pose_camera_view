# pose-camera-view

`pose-camera-view` is a custom [Flet](https://flet.dev/) extension that adds a camera-backed pose detector to Python Flet apps. It wraps the Flutter `pose_camera_view` package and exposes a `PoseCameraView` control focused on push-up tracking.

The control streams pose-state events back to Python so your app can count completed push-ups, display the current movement state, and tune elbow-angle thresholds for your use case.

Repository: <https://github.com/zaim-tech/pose_camera_view.git>

## Features

- Flet `PoseCameraView` layout control for Python apps.
- Camera-backed pose detection through the bundled Flutter extension.
- Push-up state events: `init`, `middle`, `completed`, and `neutral`.
- Convenience event flags such as `is_completed` and `is_neutral`.
- Configurable elbow-angle thresholds.
- Example Flet app included in `examples/pose_camera_view_example`.

## Requirements

- Python 3.10 or newer.
- Flet 0.85.2 or newer.
- Flutter/Flet build tooling for mobile builds.
- A target device or emulator with camera access.

This extension is intended for built Flet apps, especially mobile apps. Camera-backed Flutter controls generally need to run on a platform with a real camera permission flow.

## Installation

Add the package from this GitHub repository to your Flet app's `pyproject.toml`:

```toml
[project]
dependencies = [
    "flet>=0.85.2",
    "pose-camera-view @ git+https://github.com/zaim-tech/pose_camera_view.git",
]
```

If you use `uv`, install or sync your app dependencies:

```bash
uv sync
```

If you use `pip`, install the dependency directly:

```bash
pip install "pose-camera-view @ git+https://github.com/zaim-tech/pose_camera_view.git"
```

## Quick Start

```python
import flet as ft

from pose_camera_view import PoseCameraView, PoseDataEvent, PushUpState


def main(page: ft.Page):
    page.title = "Pose Camera View"
    page.padding = 16

    counter = ft.Text("0", size=48, weight=ft.FontWeight.BOLD)
    state_text = ft.Text(PushUpState.NEUTRAL.value.upper(), size=18)

    def handle_pose_data(e: PoseDataEvent):
        state_text.value = e.push_up_state.value.upper()

        if e.is_completed:
            counter.value = str(int(counter.value) + 1)

        page.update()

    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=0,
                            controls=[
                                ft.Text("Push-ups", size=14),
                                counter,
                            ],
                        ),
                        state_text,
                    ],
                ),
                PoseCameraView(
                    expand=True,
                    elbow_angle_min=60.0,
                    elbow_angle_max=160.0,
                    on_pose_data=handle_pose_data,
                ),
            ],
        )
    )


ft.run(main)
```

## API Reference

### `PoseCameraView`

`PoseCameraView` is a Flet `LayoutControl`, so it supports common layout properties such as `width`, `height`, `expand`, `visible`, and other standard Flet control options.

```python
PoseCameraView(
    elbow_angle_min=60.0,
    elbow_angle_max=160.0,
    on_pose_data=handle_pose_data,
)
```

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| `elbow_angle_min` | `float` | `60.0` | Minimum elbow angle used by the push-up detector for the flexed position. |
| `elbow_angle_max` | `float` | `160.0` | Maximum elbow angle used by the push-up detector for the extended position. |
| `on_pose_data` | `EventHandler[PoseDataEvent]` | `None` | Called whenever the Flutter pose detector emits a pose-state update. |

### `PoseDataEvent`

`on_pose_data` receives a `PoseDataEvent`.

| Attribute or property | Type | Description |
| --- | --- | --- |
| `push_up_state` | `PushUpState` | Current push-up tracking state. |
| `is_init` | `bool` | `True` when `push_up_state == PushUpState.INIT`. |
| `is_middle` | `bool` | `True` when `push_up_state == PushUpState.MIDDLE`. |
| `is_completed` | `bool` | `True` when `push_up_state == PushUpState.COMPLETED`. |
| `is_neutral` | `bool` | `True` when `push_up_state == PushUpState.NEUTRAL`. |

### `PushUpState`

Available states:

| State | Value | Meaning |
| --- | --- | --- |
| `PushUpState.INIT` | `"init"` | The detector has recognized the starting phase. |
| `PushUpState.MIDDLE` | `"middle"` | The detector has recognized the middle or lowered phase. |
| `PushUpState.COMPLETED` | `"completed"` | A push-up cycle has completed. |
| `PushUpState.NEUTRAL` | `"neutral"` | No tracked push-up phase is currently active. |

## Running the Example

The example app is in `examples/pose_camera_view_example`.

Using `uv`:

```bash
cd examples/pose_camera_view_example
uv run flet run
```

Using `pip`:

```bash
cd examples/pose_camera_view_example
flet run
```

For camera testing, run on a device or emulator that supports camera access.

## Building a Mobile App

Build your Flet app with the extension included:

```bash
flet build apk -v
```

For iOS:

```bash
flet build ipa -v
```

Make sure your target platform includes camera permissions. Flet and Flutter build outputs may require platform-specific permission configuration depending on your app setup.

## Project Structure

```text
pose_camera_view/
+-- src/
|   +-- pose_camera_view/
|   |   +-- __init__.py
|   |   +-- pose_camera_view.py
|   +-- flutter/
|       +-- flet_pose_camera_view/
|           +-- lib/
|           |   +-- src/
|           +-- pubspec.yaml
+-- examples/
|   +-- pose_camera_view_example/
+-- docs/
+-- pyproject.toml
+-- README.md
```

## Development

Install development dependencies:

```bash
uv sync --group dev
```

Run Python syntax checks:

```bash
python -m compileall src/pose_camera_view
```

Build documentation locally:

```bash
mkdocs serve
```

## Troubleshooting

### The camera does not open

Check that the app is running on a device or emulator with camera support and that camera permission has been granted.

### No push-ups are counted

Try adjusting `elbow_angle_min` and `elbow_angle_max`. The best thresholds can vary with camera angle, lighting, body position, and distance from the camera.

### The event handler is not called

Confirm that `on_pose_data` is passed to `PoseCameraView` and that the app is running in an environment where the Flutter camera view can initialize.

### The package cannot be installed

Use the full Git dependency URL:

```bash
pip install "pose-camera-view @ git+https://github.com/zaim-tech/pose_camera_view.git"
```

## License

See [LICENSE](LICENSE).
