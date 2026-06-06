# pose-camera-view
PoseCameraView control for Flet. It wraps the Flutter `pose_camera_view` package and exposes a camera-backed push-up pose tracker to Python.

## Installation

Add dependency to `pyproject.toml` of your Flet app:

* **Git dependency**

Link to git repository:

```
dependencies = [
  "pose-camera-view @ git+https://github.com/MyGithubAccount/pose-camera-view",
  "flet>=0.85.2",
]
```

* **uv/pip dependency**

If the package is published on pypi.org:

```
dependencies = [
  "pose-camera-view",
  "flet>=0.85.2",
]
```

Build your app:
```
flet build apk -v
```

## Usage

```python
import flet as ft

from pose_camera_view import PoseCameraView, PoseDataEvent


def main(page: ft.Page):
    count = ft.Text("0")

    def on_pose_data(e: PoseDataEvent):
        if e.is_completed:
            count.value = str(int(count.value) + 1)
            page.update()

    page.add(
        count,
        PoseCameraView(
            expand=True,
            elbow_angle_min=60.0,
            elbow_angle_max=160.0,
            on_pose_data=on_pose_data,
        ),
    )


ft.run(main)
```

`on_pose_data` receives a `PoseDataEvent`. Use `e.push_up_state` for the current state, or the shortcut flags `e.is_init`, `e.is_middle`, `e.is_completed`, and `e.is_neutral`.

## Documentation

[Link to documentation](https://MyGithubAccount.github.io/pose-camera-view/)
