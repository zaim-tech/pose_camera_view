from dataclasses import dataclass
from enum import Enum
from typing import Optional

import flet as ft


class PushUpState(str, Enum):
    INIT = "init"
    MIDDLE = "middle"
    COMPLETED = "completed"
    NEUTRAL = "neutral"


@dataclass
class PoseDataEvent(ft.Event["PoseCameraView"]):
    """
    Pose data emitted by the camera view.
    """

    push_up_state: PushUpState = PushUpState.NEUTRAL
    """
    Current push-up tracking state.
    """

    @property
    def is_init(self) -> bool:
        return self.push_up_state == PushUpState.INIT

    @property
    def is_middle(self) -> bool:
        return self.push_up_state == PushUpState.MIDDLE

    @property
    def is_completed(self) -> bool:
        return self.push_up_state == PushUpState.COMPLETED

    @property
    def is_neutral(self) -> bool:
        return self.push_up_state == PushUpState.NEUTRAL


@ft.control("pose_camera_view")
class PoseCameraView(ft.LayoutControl):
    """
    Camera-backed pose detector focused on push-up tracking.
    """

    elbow_angle_min: float = 60.0
    """
    Minimum elbow angle to consider a valid push-up flexion.
    """

    elbow_angle_max: float = 160.0
    """
    Maximum elbow angle to consider a valid push-up extension.
    """

    on_pose_data: Optional[ft.EventHandler[PoseDataEvent]] = None
    """
    Called when the Flutter pose detector emits pose data.

    The handler receives a `PoseDataEvent` with `push_up_state` and
    convenience flags such as `is_completed`.
    """
